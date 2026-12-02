# SocketServer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/SocketServer
- **Objects:** 50
- **Updated:** 2026-12-02 10:57:05

## Objects

### SocketServer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/SocketServer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseRequestHandler", 
    "BaseServer", 
    "DatagramRequestHandler", 
    "ForkingMixIn", 
    "ForkingTCPServer", 
    "ForkingUDPServer", 
    "StreamRequestHandler", 
    "TCPServer", 
    "ThreadingMixIn", 
    "ThreadingTCPServer", 
    "ThreadingUDPServer", 
    "UDPServer", 
    "_eintr_retry", 
    "errno", 
    "os", 
    "select", 
    "socket", 
    "sys", 
    "threading"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseRequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "finish", 
    "handle", 
    "setup"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.BaseRequestHandler.finish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.BaseRequestHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.BaseRequestHandler.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.BaseServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_handle_request_noblock", 
    "close_request", 
    "finish_request", 
    "handle_error", 
    "handle_request", 
    "handle_timeout", 
    "process_request", 
    "serve_forever", 
    "server_activate", 
    "server_close", 
    "shutdown", 
    "shutdown_request", 
    "timeout", 
    "verify_request"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseServer._handle_request_noblock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.BaseServer.close_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.BaseServer.finish_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.BaseServer.handle_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseServer.handle_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.BaseServer.handle_timeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Timers and Scheduling

### SocketServer.BaseServer.process_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols, Platform and System Integration

### SocketServer.BaseServer.serve_forever

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseServer.server_activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseServer.server_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseServer.shutdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.BaseServer.shutdown_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.BaseServer.verify_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.BaseServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.DatagramRequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "finish", 
    "setup"
  ], 
  "bases": [
    "SocketServer.BaseRequestHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.DatagramRequestHandler.finish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.DatagramRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.DatagramRequestHandler.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.DatagramRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.ForkingMixIn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "active_children", 
    "collect_children", 
    "handle_timeout", 
    "max_children", 
    "process_request", 
    "timeout"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.ForkingMixIn.collect_children

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.ForkingMixIn"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.ForkingMixIn.handle_timeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.ForkingMixIn"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Timers and Scheduling

### SocketServer.ForkingMixIn.process_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.ForkingMixIn"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols, Platform and System Integration

### SocketServer.ForkingTCPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ForkingMixIn", 
    "SocketServer.TCPServer"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.ForkingUDPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ForkingMixIn", 
    "SocketServer.UDPServer"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.StreamRequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "disable_nagle_algorithm", 
    "finish", 
    "rbufsize", 
    "setup", 
    "timeout", 
    "wbufsize"
  ], 
  "bases": [
    "SocketServer.BaseRequestHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.StreamRequestHandler.finish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.StreamRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.StreamRequestHandler.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.StreamRequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Networking and Protocols

### SocketServer.TCPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "address_family", 
    "allow_reuse_address", 
    "close_request", 
    "fileno", 
    "get_request", 
    "request_queue_size", 
    "server_activate", 
    "server_bind", 
    "server_close", 
    "shutdown_request", 
    "socket_type"
  ], 
  "bases": [
    "SocketServer.BaseServer"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.TCPServer.close_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.TCPServer.fileno

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.TCPServer.get_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.TCPServer.server_activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.TCPServer.server_bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.TCPServer.server_close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.TCPServer.shutdown_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.TCPServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.ThreadingMixIn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "daemon_threads", 
    "process_request", 
    "process_request_thread"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.ThreadingMixIn.process_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.ThreadingMixIn"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols, Platform and System Integration

### SocketServer.ThreadingMixIn.process_request_thread

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.ThreadingMixIn"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols, Platform and System Integration

### SocketServer.ThreadingTCPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "SocketServer.TCPServer"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.ThreadingUDPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "SocketServer.UDPServer"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.UDPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "allow_reuse_address", 
    "close_request", 
    "get_request", 
    "max_packet_size", 
    "server_activate", 
    "shutdown_request", 
    "socket_type"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.UDPServer.close_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.UDPServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.UDPServer.get_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.UDPServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer.UDPServer.server_activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.UDPServer"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### SocketServer.UDPServer.shutdown_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SocketServer.UDPServer"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Networking and Protocols

### SocketServer._eintr_retry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

## Relationships

- SocketServer - **IMPORTS** -> os (Runtime module namespace reference)
- SocketServer.StreamRequestHandler - **INHERITS** -> SocketServer.BaseRequestHandler (Runtime class __bases__)
- SocketServer.StreamRequestHandler - **DECLARES_METHOD** -> SocketServer.StreamRequestHandler.finish (Runtime class dictionary)
- SocketServer.StreamRequestHandler - **DECLARES_METHOD** -> SocketServer.StreamRequestHandler.setup (Runtime class dictionary)
- SocketServer.DatagramRequestHandler - **INHERITS** -> SocketServer.BaseRequestHandler (Runtime class __bases__)
- SocketServer.DatagramRequestHandler - **DECLARES_METHOD** -> SocketServer.DatagramRequestHandler.setup (Runtime class dictionary)
- SocketServer.DatagramRequestHandler - **DECLARES_METHOD** -> SocketServer.DatagramRequestHandler.finish (Runtime class dictionary)
- SocketServer - **IMPORTS** -> sys (Runtime module namespace reference)
- SocketServer.UDPServer - **INHERITS** -> SocketServer.TCPServer (Runtime class __bases__)
- SocketServer.UDPServer - **DECLARES_METHOD** -> SocketServer.UDPServer.get_request (Runtime class dictionary)
- SocketServer.UDPServer - **DECLARES_METHOD** -> SocketServer.UDPServer.shutdown_request (Runtime class dictionary)
- SocketServer.UDPServer - **DECLARES_METHOD** -> SocketServer.UDPServer.server_activate (Runtime class dictionary)
- SocketServer.UDPServer - **DECLARES_METHOD** -> SocketServer.UDPServer.close_request (Runtime class dictionary)
- SocketServer.ForkingUDPServer - **INHERITS** -> SocketServer.ForkingMixIn (Runtime class __bases__)
- SocketServer.ForkingUDPServer - **INHERITS** -> SocketServer.UDPServer (Runtime class __bases__)
- SocketServer.BaseRequestHandler - **DECLARES_METHOD** -> SocketServer.BaseRequestHandler.setup (Runtime class dictionary)
- SocketServer.BaseRequestHandler - **DECLARES_METHOD** -> SocketServer.BaseRequestHandler.finish (Runtime class dictionary)
- SocketServer.BaseRequestHandler - **DECLARES_METHOD** -> SocketServer.BaseRequestHandler.handle (Runtime class dictionary)
- SocketServer.ThreadingTCPServer - **INHERITS** -> SocketServer.ThreadingMixIn (Runtime class __bases__)
- SocketServer.ThreadingTCPServer - **INHERITS** -> SocketServer.TCPServer (Runtime class __bases__)
- SocketServer.ThreadingMixIn - **DECLARES_METHOD** -> SocketServer.ThreadingMixIn.process_request_thread (Runtime class dictionary)
- SocketServer.ThreadingMixIn - **DECLARES_METHOD** -> SocketServer.ThreadingMixIn.process_request (Runtime class dictionary)
- SocketServer - **IMPORTS** -> socket (Runtime module namespace reference)
- SocketServer - **IMPORTS** -> errno (Runtime module namespace reference)
- SocketServer.ThreadingUDPServer - **INHERITS** -> SocketServer.ThreadingMixIn (Runtime class __bases__)
- SocketServer.ThreadingUDPServer - **INHERITS** -> SocketServer.UDPServer (Runtime class __bases__)
- SocketServer.TCPServer - **INHERITS** -> SocketServer.BaseServer (Runtime class __bases__)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.server_activate (Runtime class dictionary)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.fileno (Runtime class dictionary)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.server_close (Runtime class dictionary)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.close_request (Runtime class dictionary)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.shutdown_request (Runtime class dictionary)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.get_request (Runtime class dictionary)
- SocketServer.TCPServer - **DECLARES_METHOD** -> SocketServer.TCPServer.server_bind (Runtime class dictionary)
- SocketServer.ForkingTCPServer - **INHERITS** -> SocketServer.ForkingMixIn (Runtime class __bases__)
- SocketServer.ForkingTCPServer - **INHERITS** -> SocketServer.TCPServer (Runtime class __bases__)
- SocketServer - **IMPORTS** -> threading (Runtime module namespace reference)
- SocketServer.ForkingMixIn - **DECLARES_METHOD** -> SocketServer.ForkingMixIn.collect_children (Runtime class dictionary)
- SocketServer.ForkingMixIn - **DECLARES_METHOD** -> SocketServer.ForkingMixIn.process_request (Runtime class dictionary)
- SocketServer.ForkingMixIn - **DECLARES_METHOD** -> SocketServer.ForkingMixIn.handle_timeout (Runtime class dictionary)
- SocketServer - **IMPORTS** -> select (Runtime module namespace reference)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.server_activate (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.handle_request (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.serve_forever (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.shutdown (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.process_request (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.verify_request (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.server_close (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.handle_timeout (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.close_request (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.shutdown_request (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.finish_request (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer._handle_request_noblock (Runtime class dictionary)
- SocketServer.BaseServer - **DECLARES_METHOD** -> SocketServer.BaseServer.handle_error (Runtime class dictionary)