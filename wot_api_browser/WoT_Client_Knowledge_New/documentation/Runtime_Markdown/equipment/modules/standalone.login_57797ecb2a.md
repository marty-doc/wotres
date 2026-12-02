# standalone.login

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/standalone.login
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:50

## Objects

### standalone.login

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/standalone/login/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HttpServer", 
    "absolute_import"
  ]
}

### standalone.login.HttpServer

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

**Additional Topics:** Client-Server Communication

### standalone.login.HttpServer._HttpServer__setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer"
}

**Additional Topics:** Client-Server Communication

### standalone.login.HttpServer._logStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer"
}

**Additional Topics:** Client-Server Communication

### standalone.login.HttpServer.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "standalone.login.HttpServer"
}

**Additional Topics:** Client-Server Communication

### standalone.login.HttpServer.start_listening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer"
}

**Additional Topics:** Client-Server Communication

### standalone.login.HttpServer.stop_listening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "standalone.login.HttpServer"
}

**Additional Topics:** Client-Server Communication

## Relationships

- standalone.login.HttpServer - **INHERITS** -> BaseHTTPServer.HTTPServer (Runtime class __bases__)
- standalone.login.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer._logStatus (Runtime class dictionary)
- standalone.login.HttpServer - **DECLARES_PROPERTY** -> standalone.login.HttpServer.name (Runtime property descriptor)
- standalone.login.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer._HttpServer__setStatus (Runtime class dictionary)
- standalone.login.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer.stop_listening (Runtime class dictionary)
- standalone.login.HttpServer - **DECLARES_METHOD** -> standalone.login.HttpServer.start_listening (Runtime class dictionary)