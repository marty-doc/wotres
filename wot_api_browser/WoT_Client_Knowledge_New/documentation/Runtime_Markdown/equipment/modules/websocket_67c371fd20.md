# websocket

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/websocket
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:49

## Objects

### websocket

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/websocket/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Client", 
    "ConnectionStatus", 
    "Listener", 
    "OpCode", 
    "absolute_import", 
    "client", 
    "constants"
  ]
}

**Additional Topics:** Networking and Protocols

### websocket.Client

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_Client__clearReconnection", 
    "_Client__impl", 
    "_Client__isReadyToDestroy", 
    "_Client__reconnection", 
    "close", 
    "isReadyToDestroy", 
    "listener", 
    "open", 
    "raw", 
    "sendBinary", 
    "sendText", 
    "status", 
    "terminate", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client._Client__clearReconnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Client"
}

**Additional Topics:** Networking and Protocols, Client-Server Communication

### websocket.Client.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client.isReadyToDestroy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Networking and Protocols

### websocket.Client.listener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Networking and Protocols

### websocket.Client.open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client.raw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client.sendBinary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client.sendText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Localization and Text, Networking and Protocols

### websocket.Client.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client.terminate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.Client.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.Client"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### websocket.ConnectionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Closed", 
    "Closing", 
    "Failed", 
    "Opened", 
    "Opening", 
    "Undefined", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Networking and Protocols

### websocket.ConnectionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.ConnectionStatus"
}

**Additional Topics:** Networking and Protocols

### websocket.Listener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Listener__em", 
    "_cOnClosed", 
    "_cOnFailed", 
    "_cOnMessage", 
    "_cOnOpened", 
    "clear", 
    "onClosed", 
    "onFailed", 
    "onMessage", 
    "onOpened"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### websocket.Listener._cOnClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Listener"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### websocket.Listener._cOnFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Listener"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### websocket.Listener._cOnMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Listener"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### websocket.Listener._cOnOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Listener"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### websocket.Listener.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.Listener"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### websocket.OpCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "Binary", 
    "Close", 
    "Continuation", 
    "ControlRsvb", 
    "ControlRsvc", 
    "ControlRsvd", 
    "ControlRsve", 
    "ControlRsvf", 
    "Ping", 
    "Pong", 
    "Rsv3", 
    "Rsv4", 
    "Rsv5", 
    "Rsv6", 
    "Rsv7", 
    "Text", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Networking and Protocols

### websocket.OpCode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.OpCode"
}

**Additional Topics:** Networking and Protocols

## Relationships

- websocket.ConnectionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- websocket.ConnectionStatus - **DECLARES_METHOD** -> websocket.ConnectionStatus._member_type_ (Runtime class dictionary)
- websocket.Listener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- websocket.Listener - **DECLARES_METHOD** -> websocket.Listener._cOnOpened (Runtime class dictionary)
- websocket.Listener - **DECLARES_METHOD** -> websocket.Listener._cOnFailed (Runtime class dictionary)
- websocket.Listener - **DECLARES_METHOD** -> websocket.Listener._cOnMessage (Runtime class dictionary)
- websocket.Listener - **DECLARES_METHOD** -> websocket.Listener._cOnClosed (Runtime class dictionary)
- websocket.Listener - **DECLARES_METHOD** -> websocket.Listener.clear (Runtime class dictionary)
- websocket - **IMPORTS** -> websocket.client (Runtime module namespace reference)
- websocket.OpCode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- websocket.OpCode - **DECLARES_METHOD** -> websocket.OpCode._member_type_ (Runtime class dictionary)
- websocket.Client - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- websocket.Client - **DECLARES_PROPERTY** -> websocket.Client.status (Runtime property descriptor)
- websocket.Client - **DECLARES_METHOD** -> websocket.Client._Client__clearReconnection (Runtime class dictionary)
- websocket.Client - **DECLARES_METHOD** -> websocket.Client.sendText (Runtime class dictionary)
- websocket.Client - **DECLARES_PROPERTY** -> websocket.Client.url (Runtime property descriptor)
- websocket.Client - **DECLARES_METHOD** -> websocket.Client.terminate (Runtime class dictionary)
- websocket.Client - **DECLARES_PROPERTY** -> websocket.Client.isReadyToDestroy (Runtime property descriptor)
- websocket.Client - **DECLARES_PROPERTY** -> websocket.Client.listener (Runtime property descriptor)
- websocket.Client - **DECLARES_PROPERTY** -> websocket.Client.raw (Runtime property descriptor)
- websocket.Client - **DECLARES_METHOD** -> websocket.Client.sendBinary (Runtime class dictionary)
- websocket.Client - **DECLARES_METHOD** -> websocket.Client.close (Runtime class dictionary)
- websocket.Client - **DECLARES_METHOD** -> websocket.Client.open (Runtime class dictionary)
- websocket - **IMPORTS** -> websocket.constants (Runtime module namespace reference)