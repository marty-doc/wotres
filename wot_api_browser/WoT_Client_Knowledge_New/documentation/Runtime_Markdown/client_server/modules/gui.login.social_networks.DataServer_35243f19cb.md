# gui.login.social_networks.DataServer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.login.social_networks.DataServer
- **Objects:** 27
- **Updated:** 2026-12-02 11:14:29

## Objects

### gui.login.social_networks.DataServer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/social_networks/DataServer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AES", 
    "Counter", 
    "DataServer", 
    "EncryptingDataServer", 
    "EncryptingThreadedDataServer", 
    "Event", 
    "HttpServer", 
    "LOG_DEBUG", 
    "RequestHandler", 
    "ThreadedDataServer", 
    "ThreadingMixIn", 
    "base64compat", 
    "hashlib", 
    "os"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.DataServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_logStatus", 
    "keepData"
  ], 
  "bases": [
    "standalone.login.HttpServer.HttpServer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.DataServer._logStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.DataServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.DataServer.keepData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, spaID, socialNetwork)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.DataServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.EncryptingDataServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "keepData", 
    "tokenSecret"
  ], 
  "bases": [
    "gui.login.social_networks.DataServer.DataServer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.EncryptingDataServer.keepData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, spaID, socialNetwork)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.EncryptingDataServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.EncryptingDataServer.tokenSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.DataServer.EncryptingDataServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.EncryptingThreadedDataServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.EncryptingDataServer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.login.social_networks.DataServer.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.login.social_networks.DataServer.HttpServer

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.HttpServer._HttpServer__setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.HttpServer._logStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.HttpServer.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.HttpServer.start_listening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.HttpServer.stop_listening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.HttpServer"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Networking and Protocols

### gui.login.social_networks.DataServer.RequestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestHandler__fetchParams", 
    "do_GET", 
    "log_request", 
    "onLogin", 
    "onLoginWithRedirect"
  ], 
  "bases": [
    "BaseHTTPServer.BaseHTTPRequestHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.login.social_networks.DataServer.RequestHandler._RequestHandler__fetchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.login.social_networks.DataServer.RequestHandler.do_GET

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.login.social_networks.DataServer.RequestHandler.log_request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.login.social_networks.DataServer.RequestHandler.onLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.login.social_networks.DataServer.RequestHandler.onLoginWithRedirect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.RequestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.login.social_networks.DataServer.ThreadedDataServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.DataServer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.ThreadingMixIn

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.DataServer.ThreadingMixIn.process_request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.ThreadingMixIn"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Networking and Protocols

### gui.login.social_networks.DataServer.ThreadingMixIn.process_request_thread

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, request, client_address)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.DataServer.ThreadingMixIn"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Networking and Protocols

## Relationships

- gui.login.social_networks.DataServer - **IMPORTS** -> hashlib (Runtime module namespace reference)
- gui.login.social_networks.DataServer.HttpServer - **INHERITS** -> BaseHTTPServer.HTTPServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.HttpServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.HttpServer._logStatus (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer - **DECLARES_PROPERTY** -> gui.login.social_networks.DataServer.HttpServer.name (Runtime property descriptor)
- gui.login.social_networks.DataServer.HttpServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.HttpServer._HttpServer__setStatus (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.HttpServer.stop_listening (Runtime class dictionary)
- gui.login.social_networks.DataServer.HttpServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.HttpServer.start_listening (Runtime class dictionary)
- gui.login.social_networks.DataServer.ThreadingMixIn - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.ThreadingMixIn.process_request_thread (Runtime class dictionary)
- gui.login.social_networks.DataServer.ThreadingMixIn - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.ThreadingMixIn.process_request (Runtime class dictionary)
- gui.login.social_networks.DataServer - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- gui.login.social_networks.DataServer - **IMPORTS** -> Crypto.Util.Counter (Runtime module namespace reference)
- gui.login.social_networks.DataServer - **IMPORTS** -> Crypto.Cipher.AES (Runtime module namespace reference)
- gui.login.social_networks.DataServer.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.login.social_networks.DataServer.Event - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.Event.clear (Runtime class dictionary)
- gui.login.social_networks.DataServer.ThreadedDataServer - **INHERITS** -> SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.DataServer.ThreadedDataServer - **INHERITS** -> gui.login.social_networks.DataServer.DataServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.DataServer - **INHERITS** -> standalone.login.HttpServer.HttpServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.DataServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.DataServer.keepData (Runtime class dictionary)
- gui.login.social_networks.DataServer.DataServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.DataServer._logStatus (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler - **INHERITS** -> BaseHTTPServer.BaseHTTPRequestHandler (Runtime class __bases__)
- gui.login.social_networks.DataServer.RequestHandler - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.RequestHandler.log_request (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.RequestHandler.onLoginWithRedirect (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.RequestHandler.do_GET (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.RequestHandler.onLogin (Runtime class dictionary)
- gui.login.social_networks.DataServer.RequestHandler - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.RequestHandler._RequestHandler__fetchParams (Runtime class dictionary)
- gui.login.social_networks.DataServer.EncryptingThreadedDataServer - **INHERITS** -> SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.DataServer.EncryptingThreadedDataServer - **INHERITS** -> gui.login.social_networks.DataServer.EncryptingDataServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.EncryptingDataServer - **INHERITS** -> gui.login.social_networks.DataServer.DataServer (Runtime class __bases__)
- gui.login.social_networks.DataServer.EncryptingDataServer - **DECLARES_PROPERTY** -> gui.login.social_networks.DataServer.EncryptingDataServer.tokenSecret (Runtime property descriptor)
- gui.login.social_networks.DataServer.EncryptingDataServer - **DECLARES_METHOD** -> gui.login.social_networks.DataServer.EncryptingDataServer.keepData (Runtime class dictionary)
- gui.login.social_networks.DataServer - **IMPORTS** -> os (Runtime module namespace reference)