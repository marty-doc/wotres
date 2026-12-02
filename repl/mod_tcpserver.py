# -*- coding: utf-8 -*-
"""
UTF-8 TCP REPL server for World of Tanks BigWorld.
Python 2.7 compatible.

The server runs for the lifetime of the game client.
"""

import codeop
import socket
import sys
import threading
import traceback

try:
    import Queue
except ImportError:
    import queue as Queue

try:
    import BigWorld
except ImportError:
    BigWorld = None


HOST = '127.0.0.1'
PORT = 2222

TICK_DELAY = 0.05
SERVER_ACCEPT_TIMEOUT = 0.5

MAX_COMMAND_SIZE = 1024 * 1024
MAX_HEADER_SIZE = 128

MAX_COMMANDS_PER_TICK = 5
MAX_PENDING_COMMANDS = 100
MAX_PENDING_RESPONSES = 256


_commands = Queue.Queue(MAX_PENDING_COMMANDS)

_command_lock = threading.Lock()
_socket_lock = threading.Lock()
_lifecycle_lock = threading.RLock()

_active_session = None
_server_socket = None
_server_thread_instance = None

_server_started = False
_generation = 0

_repl = {
    '__name__': '__tcp_repl__'
}

if BigWorld is not None:
    _repl['BigWorld'] = BigWorld

_io = threading.local()

_real_stdout = sys.stdout
_real_stderr = sys.stderr

_stdout_proxy = None
_stderr_proxy = None


# ----------------------------------------------------------------------
# Logging
# ----------------------------------------------------------------------

def log_message(message):
    try:
        if not isinstance(message, unicode):
            message = unicode(message)

        _real_stderr.write(
            u'[TCP REPL] ' + message + u'\n'
        )
        _real_stderr.flush()

    except Exception:
        pass


def log_exception():
    try:
        traceback.print_exc(file=_real_stderr)
        _real_stderr.flush()
    except Exception:
        pass


# ----------------------------------------------------------------------
# Output capture
# ----------------------------------------------------------------------

class Capture(object):

    def __init__(self):
        self.parts = []

    def write(self, data):
        if isinstance(data, unicode):
            self.parts.append(data)
        else:
            self.parts.append(
                data.decode('utf-8', 'replace')
            )

    def flush(self):
        pass

    def getvalue(self):
        return u''.join(self.parts)


class StreamProxy(object):

    def __init__(self, real_stream, capture_name):
        self.real_stream = real_stream
        self.capture_name = capture_name

    def write(self, data):
        capture = getattr(
            _io,
            self.capture_name,
            None
        )

        if capture is not None:
            capture.write(data)
        else:
            self.real_stream.write(data)

    def flush(self):
        capture = getattr(
            _io,
            self.capture_name,
            None
        )

        if capture is not None:
            capture.flush()
        else:
            self.real_stream.flush()

    def __getattr__(self, name):
        return getattr(self.real_stream, name)


def install_streams():
    global _stdout_proxy
    global _stderr_proxy

    if _stdout_proxy is None:
        _stdout_proxy = StreamProxy(
            _real_stdout,
            'stdout'
        )

    if _stderr_proxy is None:
        _stderr_proxy = StreamProxy(
            _real_stderr,
            'stderr'
        )

    if sys.stdout is _real_stdout:
        sys.stdout = _stdout_proxy

    if sys.stderr is _real_stderr:
        sys.stderr = _stderr_proxy


def restore_streams():
    if sys.stdout is _stdout_proxy:
        sys.stdout = _real_stdout

    if sys.stderr is _stderr_proxy:
        sys.stderr = _real_stderr


# ----------------------------------------------------------------------
# Client session
# ----------------------------------------------------------------------

class ClientSession(object):

    def __init__(self, sock, generation):
        self.sock = sock
        self.generation = generation

        self.closed = threading.Event()
        self.close_lock = threading.Lock()

        self.send_queue = Queue.Queue(
            MAX_PENDING_RESPONSES
        )

    def send_frame(
        self,
        message_type,
        command_id,
        payload=u''
    ):
        if self.closed.is_set():
            return False

        if not isinstance(payload, unicode):
            if isinstance(payload, str):
                payload = payload.decode(
                    'utf-8',
                    'replace'
                )
            else:
                payload = unicode(payload)

        payload_bytes = payload.encode('utf-8')

        header = '%s %d %d\n' % (
            message_type,
            int(command_id),
            len(payload_bytes)
        )

        try:
            self.send_queue.put_nowait(
                header + payload_bytes
            )
            return True

        except Queue.Full:
            log_message(
                'Send queue is full. Closing client session.'
            )
            self.close()
            return False

    def sender_thread(self):
        while not self.closed.is_set():

            try:
                frame = self.send_queue.get(
                    True,
                    0.2
                )

            except Queue.Empty:
                continue

            try:
                if self.closed.is_set():
                    break

                self.sock.sendall(frame)

            except (socket.error, IOError):
                log_message(
                    'Socket error in sender thread:'
                )
                log_exception()

                self.close()
                break

            except Exception:
                log_message(
                    'Unexpected error in sender thread:'
                )
                log_exception()

                self.close()
                break

            finally:
                self.send_queue.task_done()

    def start_sender(self):
        thread = threading.Thread(
            target=self.sender_thread
        )
        thread.daemon = True
        thread.start()

    def close(self):
        with self.close_lock:
            if self.closed.is_set():
                return

            self.closed.set()

            try:
                self.sock.shutdown(socket.SHUT_RDWR)
            except Exception:
                pass

            try:
                self.sock.close()
            except Exception:
                pass


# ----------------------------------------------------------------------
# Session state
# ----------------------------------------------------------------------

def send_frame(
    session,
    message_type,
    command_id,
    payload=u''
):
    if session is None:
        return False

    return session.send_frame(
        message_type,
        command_id,
        payload
    )


def is_active_session(session, generation):
    with _socket_lock:
        return (
            session is _active_session
            and session.generation == generation
            and not session.closed.is_set()
        )


def is_running(generation):
    with _lifecycle_lock:
        return (
            _server_started
            and generation == _generation
        )


# ----------------------------------------------------------------------
# Command queue
# ----------------------------------------------------------------------

def enqueue_command(session, command_id, source):
    """
    Add a command only if its session is still active.
    """

    with _command_lock:

        if not is_active_session(
            session,
            session.generation
        ):
            return False

        try:
            _commands.put_nowait((
                session,
                command_id,
                source
            ))

            return True

        except Queue.Full:
            return False


def get_next_command():
    with _command_lock:
        try:
            return _commands.get_nowait()

        except Queue.Empty:
            return None


def discard_session_commands(session):
    """
    Remove queued commands belonging to one disconnected session.
    Preserve commands belonging to other sessions.
    """

    with _command_lock:
        preserved = []

        while True:
            try:
                item = _commands.get_nowait()

            except Queue.Empty:
                break

            _commands.task_done()

            if item[0] is not session:
                preserved.append(item)

        for item in preserved:
            try:
                _commands.put_nowait(item)
            except Queue.Full:
                log_message(
                    'Could not restore a queued command.'
                )


def clear_command_queue():
    with _command_lock:
        while True:
            try:
                _commands.get_nowait()

            except Queue.Empty:
                break

            else:
                _commands.task_done()


# ----------------------------------------------------------------------
# Python execution
# ----------------------------------------------------------------------

def execute_code(code):
    stdout_capture = Capture()
    stderr_capture = Capture()

    _io.stdout = stdout_capture
    _io.stderr = stderr_capture

    try:
        exec code in _repl, _repl

    except Exception:
        traceback.print_exc(
            file=stderr_capture
        )

    finally:
        _io.stdout = None
        _io.stderr = None

    return (
        stdout_capture.getvalue(),
        stderr_capture.getvalue()
    )


def process_commands(generation):
    processed = 0

    if not is_running(generation):
        return

    try:
        while (
            processed < MAX_COMMANDS_PER_TICK
            and is_running(generation)
        ):

            item = get_next_command()

            if item is None:
                break

            session, command_id, source = item

            try:
                if not is_active_session(
                    session,
                    generation
                ):
                    continue

                code = compile(
                    source,
                    '<tcp-repl>',
                    'single'
                )

                output, error = execute_code(code)

                if not is_active_session(
                    session,
                    generation
                ):
                    continue

                if error:
                    send_frame(
                        session,
                        'ERROR',
                        command_id,
                        error
                    )

                else:
                    send_frame(
                        session,
                        'RESULT',
                        command_id,
                        output if output else u'OK\n'
                    )

                send_frame(
                    session,
                    'END',
                    command_id
                )

            except Exception:
                error_text = traceback.format_exc()

                if not isinstance(error_text, unicode):
                    error_text = error_text.decode(
                        'utf-8',
                        'replace'
                    )

                log_message(
                    'Error while processing command %d:' %
                    command_id
                )
                log_message(error_text)

                send_frame(
                    session,
                    'ERROR',
                    command_id,
                    error_text
                )

                send_frame(
                    session,
                    'END',
                    command_id
                )

            finally:
                _commands.task_done()
                processed += 1

    finally:
        if is_running(generation):
            try:
                BigWorld.callback(
                    TICK_DELAY,
                    lambda: process_commands(generation)
                )

            except Exception:
                log_message(
                    'Could not schedule next BigWorld callback:'
                )
                log_exception()
                fail_server(generation)


# ----------------------------------------------------------------------
# Socket receiving
# ----------------------------------------------------------------------

def receive_exactly(reader, size):
    chunks = []
    remaining = size

    while remaining:
        chunk = reader.read(remaining)

        if not chunk:
            return None

        chunks.append(chunk)
        remaining -= len(chunk)

    return ''.join(chunks)


def client_thread(session):
    global _active_session

    reader = None

    try:
        reader = session.sock.makefile('rb')

        log_message(
            'Client connected.'
        )

        send_frame(
            session,
            'HELLO',
            0,
            u'Connected to WoT BigWorld REPL. UTF-8 mode.'
        )

        while (
            not session.closed.is_set()
            and is_running(session.generation)
            and is_active_session(
                session,
                session.generation
            )
        ):

            header = reader.readline(
                MAX_HEADER_SIZE + 1
            )

            if not header:
                break

            if (
                len(header) > MAX_HEADER_SIZE
                or not header.endswith('\n')
            ):
                send_frame(
                    session,
                    'ERROR',
                    0,
                    u'Invalid command header'
                )
                break

            try:
                parts = header.strip().split()

                if len(parts) != 3:
                    raise ValueError(
                        'Invalid frame header'
                    )

                if parts[0] != 'COMMAND':
                    raise ValueError(
                        'Unexpected frame type'
                    )

                command_id = int(parts[1])
                payload_size = int(parts[2])

                if command_id < 1:
                    raise ValueError(
                        'Invalid command ID'
                    )

                if not 0 <= payload_size <= MAX_COMMAND_SIZE:
                    raise ValueError(
                        'Command size limit exceeded'
                    )

            except (ValueError, TypeError):
                send_frame(
                    session,
                    'ERROR',
                    0,
                    u'Invalid command frame'
                )
                break

            payload_bytes = receive_exactly(
                reader,
                payload_size
            )

            if payload_bytes is None:
                break

            try:
                source = payload_bytes.decode('utf-8')

            except UnicodeDecodeError:
                send_frame(
                    session,
                    'ERROR',
                    command_id,
                    u'Command is not valid UTF-8'
                )

                send_frame(
                    session,
                    'END',
                    command_id
                )
                continue

            try:
                compiled = codeop.compile_command(
                    source,
                    '<tcp-repl>',
                    'single'
                )

                if compiled is None:
                    send_frame(
                        session,
                        'ERROR',
                        command_id,
                        u'Incomplete Python input'
                    )

                    send_frame(
                        session,
                        'END',
                        command_id
                    )
                    continue

            except (
                SyntaxError,
                OverflowError,
                ValueError
            ):
                error_text = traceback.format_exc()

                if not isinstance(error_text, unicode):
                    error_text = error_text.decode(
                        'utf-8',
                        'replace'
                    )

                send_frame(
                    session,
                    'ERROR',
                    command_id,
                    error_text
                )

                send_frame(
                    session,
                    'END',
                    command_id
                )
                continue

            if not enqueue_command(
                session,
                command_id,
                source
            ):
                if is_active_session(
                    session,
                    session.generation
                ):
                    send_frame(
                        session,
                        'ERROR',
                        command_id,
                        u'Server command queue is full'
                    )

                    send_frame(
                        session,
                        'END',
                        command_id
                    )

                else:
                    break

    except (socket.error, IOError):
        log_message(
            'Socket error in client thread:'
        )
        log_exception()

    except Exception:
        log_message(
            'Unexpected error in client thread:'
        )
        log_exception()

    finally:
        if reader is not None:
            try:
                reader.close()
            except Exception:
                pass

        session.close()
        discard_session_commands(session)

        with _socket_lock:
            if _active_session is session:
                _active_session = None

        log_message(
            'Client disconnected.'
        )


# ----------------------------------------------------------------------
# Internal failure handling
# ----------------------------------------------------------------------

def fail_server(generation):
    global _server_started
    global _generation
    global _active_session
    global _server_socket

    with _lifecycle_lock:
        if generation != _generation:
            return

        _server_started = False
        _generation += 1

        server_sock = _server_socket
        _server_socket = None

    with _socket_lock:
        session = _active_session
        _active_session = None

    if session is not None:
        session.close()

    if server_sock is not None:
        try:
            server_sock.close()
        except Exception:
            pass

    clear_command_queue()
    restore_streams()

    log_message(
        'Server stopped because of an internal failure.'
    )


# ----------------------------------------------------------------------
# Server thread
# ----------------------------------------------------------------------

def server_thread(generation):
    global _server_socket
    global _active_session

    server_sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:
        server_sock.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        server_sock.settimeout(
            SERVER_ACCEPT_TIMEOUT
        )

        server_sock.bind((HOST, PORT))
        server_sock.listen(1)

    except Exception:
        log_message(
            'Could not start TCP listener:'
        )
        log_exception()

        try:
            server_sock.close()
        except Exception:
            pass

        fail_server(generation)
        return

    with _lifecycle_lock:
        if not is_running(generation):
            server_sock.close()
            return

        _server_socket = server_sock

    log_message(
        'Listening on %s:%d.' % (HOST, PORT)
    )

    while is_running(generation):

        try:
            client_sock, address = server_sock.accept()

        except socket.timeout:
            continue

        except (socket.error, IOError):
            if is_running(generation):
                log_message(
                    'Socket error in server accept:'
                )
                log_exception()
                fail_server(generation)

            break

        # IMPORTANT:
        # Explicitly set the accepted socket to blocking mode.
        # This prevents WSAEWOULDBLOCK (10035) in reader.readline().
        try:
            client_sock.settimeout(None)

        except (socket.error, IOError):
            log_message(
                'Could not set blocking mode for client socket:'
            )
            log_exception()

            try:
                client_sock.close()
            except Exception:
                pass

            continue

        if not is_running(generation):
            try:
                client_sock.close()
            except Exception:
                pass
            break

        log_message(
            'Incoming connection from %s:%s.' %
            (address[0], address[1])
        )

        session = ClientSession(
            client_sock,
            generation
        )

        with _socket_lock:
            old_session = _active_session
            _active_session = session

        if old_session is not None:
            log_message(
                'Replacing previous client session.'
            )

            old_session.close()
            discard_session_commands(old_session)

        try:
            session.start_sender()

            thread = threading.Thread(
                target=client_thread,
                args=(session,)
            )
            thread.daemon = True
            thread.start()

        except Exception:
            log_message(
                'Could not start client threads:'
            )
            log_exception()

            session.close()

            with _socket_lock:
                if _active_session is session:
                    _active_session = None

    try:
        server_sock.close()
    except Exception:
        pass

    with _lifecycle_lock:
        if _server_socket is server_sock:
            _server_socket = None

    log_message(
        'TCP listener thread exited.'
    )


# ----------------------------------------------------------------------
# Startup
# ----------------------------------------------------------------------

def start():
    global _server_started
    global _generation
    global _server_thread_instance

    if BigWorld is None:
        log_message(
            'BigWorld module is not available.'
        )
        return False

    with _lifecycle_lock:

        if _server_started:
            return True

        if (
            _server_thread_instance is not None
            and _server_thread_instance.is_alive()
        ):
            log_message(
                'Previous server thread is still running.'
            )
            return False

        _generation += 1
        generation = _generation

        _server_started = True

        install_streams()

        thread = threading.Thread(
            target=server_thread,
            args=(generation,)
        )
        thread.daemon = True
        _server_thread_instance = thread

        try:
            thread.start()

        except Exception:
            _server_started = False
            restore_streams()
            raise

    try:
        BigWorld.callback(
            TICK_DELAY,
            lambda: process_commands(generation)
        )

    except Exception:
        log_message(
            'Could not schedule initial BigWorld callback:'
        )
        log_exception()

        fail_server(generation)
        raise

    log_message(
        'Server startup requested.'
    )

    return True


def init():
    return start()