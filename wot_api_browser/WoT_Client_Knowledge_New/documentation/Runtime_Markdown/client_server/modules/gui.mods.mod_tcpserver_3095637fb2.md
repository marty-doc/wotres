# gui.mods.mod_tcpserver

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.mods.mod_tcpserver
- **Objects:** 48
- **Updated:** 2026-12-02 11:14:44

## Objects

### gui.mods.mod_tcpserver

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_tcpserver.pyc

**Documentation:**

UTF-8 TCP REPL server for World of Tanks BigWorld.
Python 2.7 compatible.

The server runs for the lifetime of the game client.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "BigWorld", 
    "Capture", 
    "ClientSession", 
    "HOST", 
    "MAX_COMMANDS_PER_TICK", 
    "MAX_COMMAND_SIZE", 
    "MAX_HEADER_SIZE", 
    "MAX_PENDING_COMMANDS", 
    "MAX_PENDING_RESPONSES", 
    "PORT", 
    "Queue", 
    "SERVER_ACCEPT_TIMEOUT", 
    "StreamProxy", 
    "TICK_DELAY", 
    "_active_session", 
    "_command_lock", 
    "_commands", 
    "_generation", 
    "_io", 
    "_lifecycle_lock", 
    "_real_stderr", 
    "_real_stdout", 
    "_repl", 
    "_server_socket", 
    "_server_started", 
    "_server_thread_instance", 
    "_socket_lock", 
    "_stderr_proxy", 
    "_stdout_proxy", 
    "clear_command_queue", 
    "client_thread", 
    "codeop", 
    "discard_session_commands", 
    "enqueue_command", 
    "execute_code", 
    "fail_server", 
    "get_next_command", 
    "init", 
    "install_streams", 
    "is_active_session", 
    "is_running", 
    "log_exception", 
    "log_message", 
    "process_commands", 
    "receive_exactly", 
    "restore_streams", 
    "send_frame", 
    "server_thread", 
    "socket", 
    "start", 
    "sys", 
    "threading", 
    "traceback"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Networking and Protocols

### gui.mods.mod_tcpserver.Capture

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "flush", 
    "getvalue", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.Capture.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.Capture"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.Capture.getvalue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.Capture"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.Capture.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.Capture"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.ClientSession

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "close", 
    "send_frame", 
    "sender_thread", 
    "start_sender"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.ClientSession.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.ClientSession"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.ClientSession.send_frame

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.ClientSession"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.ClientSession.sender_thread

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.ClientSession"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.ClientSession.start_sender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.ClientSession"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.HOST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

127.0.0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.MAX_COMMANDS_PER_TICK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.mods.mod_tcpserver.MAX_COMMAND_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1048576

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.MAX_HEADER_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

128

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.MAX_PENDING_COMMANDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.MAX_PENDING_RESPONSES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

256

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.PORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2222

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.SERVER_ACCEPT_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.mods.mod_tcpserver.StreamProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "flush", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.StreamProxy.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.StreamProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.StreamProxy.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_tcpserver.StreamProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.TICK_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._active_session

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "generation", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "close_lock", 
      "type": "thread.lock"
    }, 
    {
      "name": "sock", 
      "type": "socket._socketobject"
    }, 
    {
      "name": "send_queue", 
      "type": "__builtin__.instance"
    }, 
    {
      "name": "closed", 
      "type": "threading._Event"
    }
  ], 
  "class": "gui.mods.mod_tcpserver.ClientSession"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._generation

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._lifecycle_lock

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._server_started

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._server_thread_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_Thread__name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_Thread__ident", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_Thread__block", 
      "type": "threading._Condition"
    }, 
    {
      "name": "_Thread__target", 
      "type": "__builtin__.function"
    }, 
    {
      "name": "_Thread__daemonic", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Thread__stopped", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Thread__kwargs", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_Thread__args", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_Thread__started", 
      "type": "threading._Event"
    }, 
    {
      "name": "_Thread__initialized", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_Thread__stderr", 
      "type": "gui.mods.mod_tcpserver.StreamProxy"
    }
  ], 
  "class": "threading.Thread"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._stderr_proxy

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "real_stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "capture_name", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.mods.mod_tcpserver.StreamProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver._stdout_proxy

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "real_stream", 
      "type": "BigWorld.PyOutputStream"
    }, 
    {
      "name": "capture_name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "softspace", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.mods.mod_tcpserver.StreamProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.clear_command_queue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.mods.mod_tcpserver.client_thread

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (session)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.discard_session_commands

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (session)

**Documentation:**

Remove queued commands belonging to one disconnected session.
    Preserve commands belonging to other sessions.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.mods.mod_tcpserver.enqueue_command

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (session, command_id, source)

**Documentation:**

Add a command only if its session is still active.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.mods.mod_tcpserver.execute_code

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.fail_server

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (generation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.get_next_command

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.install_streams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.is_active_session

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (session, generation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.is_running

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (generation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.log_exception

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.mods.mod_tcpserver.log_message

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.process_commands

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (generation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.mods.mod_tcpserver.receive_exactly

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reader, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.restore_streams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### gui.mods.mod_tcpserver.send_frame

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.server_thread

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (generation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.mods.mod_tcpserver.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.mods.mod_tcpserver.Capture - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_tcpserver.Capture - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.Capture.write (Runtime class dictionary)
- gui.mods.mod_tcpserver.Capture - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.Capture.flush (Runtime class dictionary)
- gui.mods.mod_tcpserver.Capture - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.Capture.getvalue (Runtime class dictionary)
- gui.mods.mod_tcpserver - **EXPOSES_RUNTIME_INSTANCE** -> threading._RLock (Instance found in module global namespace)
- gui.mods.mod_tcpserver.ClientSession - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_tcpserver.ClientSession - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.ClientSession.send_frame (Runtime class dictionary)
- gui.mods.mod_tcpserver.ClientSession - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.ClientSession.start_sender (Runtime class dictionary)
- gui.mods.mod_tcpserver.ClientSession - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.ClientSession.close (Runtime class dictionary)
- gui.mods.mod_tcpserver.ClientSession - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.ClientSession.sender_thread (Runtime class dictionary)
- gui.mods.mod_tcpserver - **EXPOSES_RUNTIME_INSTANCE** -> gui.mods.mod_tcpserver.StreamProxy (Instance found in module global namespace)
- gui.mods.mod_tcpserver - **IMPORTS** -> threading (Runtime module namespace reference)
- gui.mods.mod_tcpserver - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.mods.mod_tcpserver - **EXPOSES_RUNTIME_INSTANCE** -> gui.mods.mod_tcpserver.ClientSession (Instance found in module global namespace)
- gui.mods.mod_tcpserver - **IMPORTS** -> Queue (Runtime module namespace reference)
- gui.mods.mod_tcpserver - **IMPORTS** -> codeop (Runtime module namespace reference)
- gui.mods.mod_tcpserver.StreamProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_tcpserver.StreamProxy - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.StreamProxy.write (Runtime class dictionary)
- gui.mods.mod_tcpserver.StreamProxy - **DECLARES_METHOD** -> gui.mods.mod_tcpserver.StreamProxy.flush (Runtime class dictionary)
- gui.mods.mod_tcpserver - **EXPOSES_RUNTIME_INSTANCE** -> gui.mods.mod_tcpserver.StreamProxy (Instance found in module global namespace)
- gui.mods.mod_tcpserver - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.mods.mod_tcpserver - **IMPORTS** -> socket (Runtime module namespace reference)
- gui.mods.mod_tcpserver - **IMPORTS** -> traceback (Runtime module namespace reference)
- gui.mods.mod_tcpserver - **EXPOSES_RUNTIME_INSTANCE** -> threading.Thread (Instance found in module global namespace)