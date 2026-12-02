# -*- coding: utf-8 -*-
"""
UTF-8 TCP REPL client for World of Tanks BigWorld.
Compatible with Python 2.7.
"""

import codeop
import socket
import sys


HOST = '127.0.0.1'
PORT = 2222

MAX_HEADER_SIZE = 128
MAX_RESPONSE_SIZE = 16 * 1024 * 1024
MAX_COMMAND_SIZE = 1024 * 1024


# ----------------------------------------------------------------------
# Console encoding
# ----------------------------------------------------------------------

def console_to_unicode(value):
    encoding = sys.stdin.encoding or 'utf-8'

    return value.decode(
        encoding,
        'replace'
    )


def write_console(value):
    if isinstance(value, unicode):
        text = value
    elif isinstance(value, str):
        text = value.decode('utf-8', 'replace')
    else:
        text = unicode(value)

    encoding = sys.stdout.encoding or 'utf-8'

    sys.stdout.write(
        text.encode(encoding, 'replace')
    )
    sys.stdout.flush()


# ----------------------------------------------------------------------
# Protocol receiving
# ----------------------------------------------------------------------

def read_frame_header(sock):
    data = []

    while True:
        char = sock.recv(1)

        if not char:
            if data:
                raise IOError(
                    'Connection closed during response header'
                )

            return None

        if char == '\n':
            return ''.join(data)

        data.append(char)

        if len(data) > MAX_HEADER_SIZE:
            raise ValueError(
                'Response header is too long'
            )


def receive_exactly(sock, size):
    chunks = []
    remaining = size

    while remaining:
        chunk = sock.recv(remaining)

        if not chunk:
            raise IOError(
                'Server disconnected during response'
            )

        chunks.append(chunk)
        remaining -= len(chunk)

    return ''.join(chunks)


def parse_frame_header(header):
    try:
        parts = header.split()

        if len(parts) != 3:
            raise ValueError(
                'Invalid response header'
            )

        frame_type = parts[0]
        command_id = int(parts[1])
        payload_size = int(parts[2])

        if frame_type not in (
            'HELLO',
            'RESULT',
            'ERROR',
            'END'
        ):
            raise ValueError(
                'Unknown response frame type'
            )

        if command_id < 0:
            raise ValueError(
                'Invalid response command ID'
            )

        if not 0 <= payload_size <= MAX_RESPONSE_SIZE:
            raise ValueError(
                'Invalid response payload size'
            )

        return (
            frame_type,
            command_id,
            payload_size
        )

    except (ValueError, TypeError):
        raise ValueError(
            'Invalid response frame header'
        )


def receive_response(sock, expected_id):
    received_hello = False

    while True:
        header = read_frame_header(sock)

        if header is None:
            raise IOError(
                'Server disconnected'
            )

        (
            frame_type,
            command_id,
            payload_size
        ) = parse_frame_header(header)

        payload = receive_exactly(
            sock,
            payload_size
        )

        # --------------------------------------------------------------
        # Initial greeting
        # --------------------------------------------------------------

        if frame_type == 'HELLO':

            if expected_id != 0:
                raise ValueError(
                    'Unexpected HELLO frame'
                )

            if received_hello or command_id != 0:
                raise ValueError(
                    'Invalid HELLO frame'
                )

            write_console(
                payload.decode('utf-8', 'replace')
            )

            write_console(u'\n')

            received_hello = True
            return

        # --------------------------------------------------------------
        # Command response
        # --------------------------------------------------------------

        if expected_id == 0:
            raise ValueError(
                'Unexpected command response'
            )

        if command_id != expected_id:
            raise ValueError(
                'Unexpected response command ID'
            )

        if frame_type in ('RESULT', 'ERROR'):

            write_console(
                payload.decode('utf-8', 'replace')
            )

        elif frame_type == 'END':

            if payload_size != 0:
                raise ValueError(
                    'END frame must have an empty payload'
                )

            return


# ----------------------------------------------------------------------
# Protocol sending
# ----------------------------------------------------------------------

def send_command(sock, command_id, source):
    payload = source.encode('utf-8')

    if len(payload) > MAX_COMMAND_SIZE:
        raise ValueError(
            'Command size limit exceeded'
        )

    header = 'COMMAND %d %d\n' % (
        command_id,
        len(payload)
    )

    sock.sendall(
        header + payload
    )


# ----------------------------------------------------------------------
# Main console loop
# ----------------------------------------------------------------------

def main():
    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    try:
        sock.connect((HOST, PORT))

    except socket.error as exc:
        write_console(
            u'[CONNECTION ERROR] %s\n' % unicode(exc)
        )

        sock.close()
        return 1

    command_id = 0
    source_lines = []
    prompt = '>>> '

    try:
        # Receive server greeting.
        receive_response(sock, 0)

        while True:

            try:
                raw_line = raw_input(prompt)

            except (EOFError, KeyboardInterrupt):
                write_console(
                    u'\n[CLIENT] Closing connection.\n'
                )
                break

            line = console_to_unicode(raw_line)

            if not source_lines and not line.strip():
                continue

            source_lines.append(line)

            source = u'\n'.join(source_lines)

            try:
                compiled = codeop.compile_command(
                    source,
                    '<console>',
                    'single'
                )

            except (
                SyntaxError,
                OverflowError,
                ValueError
            ) as exc:

                write_console(
                    u'[SYNTAX ERROR] %s\n' % unicode(exc)
                )

                source_lines = []
                prompt = '>>> '
                continue

            if compiled is None:
                prompt = '... '
                continue

            command_id += 1

            try:
                send_command(
                    sock,
                    command_id,
                    source
                )

                receive_response(
                    sock,
                    command_id
                )

            except (
                socket.error,
                IOError,
                ValueError
            ):
                raise

            source_lines = []
            prompt = '>>> '

    except (
        socket.error,
        IOError,
        ValueError
    ) as exc:

        write_console(
            u'\n[CONNECTION ERROR] %s\n' % unicode(exc)
        )

    finally:
        try:
            sock.shutdown(socket.SHUT_RDWR)
        except Exception:
            pass

        sock.close()

    return 0


if __name__ == '__main__':
    sys.exit(main())