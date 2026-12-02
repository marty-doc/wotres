# standalone.login.HttpServer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/standalone.login.HttpServer
- **Objects:** 33
- **Updated:** 2026-12-02 11:22:50

## Objects

### standalone.login.HttpServer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/standalone/login/HttpServer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HTTPServer", 
    "HttpServer", 
    "SocketError", 
    "Thread", 
    "absolute_import", 
    "sys"
  ]
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HTTPServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "allow_reuse_address", 
    "server_bind"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HTTPServer.server_bind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.HTTPServer"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HttpServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_HttpServer__BIND_ADDRESS", 
    "_HttpServer__PORTS_POOL", 
    "_HttpServer__setStatus", 
    "_logStatus", 
    "allow_reuse_address", 
    "name", 
    "start_listening", 
    "stop_listening"
  ], 
  "bases": [
    "BaseHTTPServer.HTTPServer"
  ]
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HttpServer._HttpServer__setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HttpServer._logStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HttpServer.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HttpServer.start_listening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.HttpServer.stop_listening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.SocketError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### standalone.login.HttpServer.Thread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_Thread__bootstrap", 
    "_Thread__bootstrap_inner", 
    "_Thread__delete", 
    "_Thread__exc_clear", 
    "_Thread__exc_info", 
    "_Thread__initialized", 
    "_Thread__stop", 
    "_block", 
    "_reset_internal_locks", 
    "_set_daemon", 
    "_set_ident", 
    "daemon", 
    "getName", 
    "ident", 
    "isAlive", 
    "isDaemon", 
    "is_alive", 
    "join", 
    "name", 
    "run", 
    "setDaemon", 
    "setName", 
    "start"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._Thread__bootstrap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._Thread__bootstrap_inner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._Thread__delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._Thread__exc_clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### standalone.login.HttpServer.Thread._Thread__exc_info

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### standalone.login.HttpServer.Thread._Thread__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._block

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._reset_internal_locks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._set_daemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread._set_ident

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.daemon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.ident

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.isDaemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.is_alive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.setDaemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, daemonic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

### standalone.login.HttpServer.Thread.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer.Thread"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- standalone.login.HttpServer - **IMPORTS** -> sys (Runtime module namespace reference)
- standalone.login.HttpServer.HTTPServer - **INHERITS** -> SocketServer.TCPServer (Runtime class __bases__)
- standalone.login.HttpServer.HTTPServer - **DECLARES_METHOD** -> standalone.login.HttpServer.HTTPServer.server_bind (Runtime class dictionary)
- standalone.login.HttpServer.SocketError - **INHERITS** -> exceptions.IOError (Runtime class __bases__)
- standalone.login.HttpServer.HttpServer - **INHERITS** -> BaseHTTPServer.HTTPServer (Runtime class __bases__)
- standalone.login.HttpServer.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer.HttpServer._logStatus (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer - **DECLARES_PROPERTY** -> standalone.login.HttpServer.HttpServer.name (Runtime property descriptor)
- standalone.login.HttpServer.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer.HttpServer._HttpServer__setStatus (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer.HttpServer.stop_listening (Runtime class dictionary)
- standalone.login.HttpServer.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer.HttpServer.start_listening (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.run (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.setName (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_PROPERTY** -> standalone.login.HttpServer.Thread._block (Runtime property descriptor)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._Thread__bootstrap (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.setDaemon (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.isDaemon (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.isAlive (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._Thread__exc_clear (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._set_daemon (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_PROPERTY** -> standalone.login.HttpServer.Thread.daemon (Runtime property descriptor)
- standalone.login.HttpServer.Thread - **DECLARES_PROPERTY** -> standalone.login.HttpServer.Thread.ident (Runtime property descriptor)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.join (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_PROPERTY** -> standalone.login.HttpServer.Thread.name (Runtime property descriptor)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.start (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._Thread__bootstrap_inner (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.getName (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._set_ident (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._Thread__exc_info (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._Thread__delete (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread.is_alive (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._reset_internal_locks (Runtime class dictionary)
- standalone.login.HttpServer.Thread - **DECLARES_METHOD** -> standalone.login.HttpServer.Thread._Thread__stop (Runtime class dictionary)