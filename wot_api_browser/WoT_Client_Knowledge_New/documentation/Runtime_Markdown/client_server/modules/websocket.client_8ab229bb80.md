# websocket.client

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/websocket.client
- **Objects:** 35
- **Updated:** 2026-12-02 11:23:49

## Objects

### websocket.client

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/websocket/client.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "Client", 
    "ConnectionStatus", 
    "Event", 
    "Listener", 
    "OpCode", 
    "_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_BACK_OFF_MAX_DELAY", 
    "_BACK_OFF_MIN_DELAY", 
    "_BACK_OFF_MODIFIER", 
    "_Reconnection", 
    "_logger", 
    "_websocket", 
    "absolute_import", 
    "backoff", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client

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

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client._Client__clearReconnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client.Client.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client.isReadyToDestroy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Networking and Protocols

### websocket.client.Client.listener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.Client.open

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client.raw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client.sendBinary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client.sendText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Networking and Protocols

### websocket.client.Client.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client.terminate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.Client.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "websocket.client.Client"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.ConnectionStatus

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

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client.ConnectionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.ConnectionStatus"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client.Listener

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.Listener._cOnClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Listener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.Listener._cOnFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Listener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.Listener._cOnMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Listener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.Listener._cOnOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Listener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.Listener.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.Listener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### websocket.client.OpCode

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

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client.OpCode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client.OpCode"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client._BACK_OFF_EXP_RANDOM_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client._BACK_OFF_MAX_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Timers and Scheduling

### websocket.client._BACK_OFF_MIN_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols, Timers and Scheduling

### websocket.client._BACK_OFF_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### websocket.client._Reconnection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Reconnection__callbackID", 
    "_Reconnection__client", 
    "_Reconnection__doNextOpen", 
    "_Reconnection__expBackOff", 
    "_Reconnection__onClosed", 
    "_Reconnection__onFailed", 
    "_Reconnection__onOpened", 
    "clear", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._Reconnection._Reconnection__doNextOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client._Reconnection"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._Reconnection._Reconnection__onClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client._Reconnection"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._Reconnection._Reconnection__onFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server, code, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client._Reconnection"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._Reconnection._Reconnection__onOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, server)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client._Reconnection"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._Reconnection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client._Reconnection"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._Reconnection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "websocket.client._Reconnection"
}

**Additional Topics:** Networking and Protocols, Equipment and Consumables

### websocket.client._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Networking and Protocols

## Relationships

- websocket.client.Listener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- websocket.client.Listener - **DECLARES_METHOD** -> websocket.client.Listener._cOnOpened (Runtime class dictionary)
- websocket.client.Listener - **DECLARES_METHOD** -> websocket.client.Listener._cOnFailed (Runtime class dictionary)
- websocket.client.Listener - **DECLARES_METHOD** -> websocket.client.Listener._cOnMessage (Runtime class dictionary)
- websocket.client.Listener - **DECLARES_METHOD** -> websocket.client.Listener._cOnClosed (Runtime class dictionary)
- websocket.client.Listener - **DECLARES_METHOD** -> websocket.client.Listener.clear (Runtime class dictionary)
- websocket.client - **IMPORTS** -> _websocket (Runtime module namespace reference)
- websocket.client - **IMPORTS** -> logging (Runtime module namespace reference)
- websocket.client._Reconnection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- websocket.client._Reconnection - **DECLARES_METHOD** -> websocket.client._Reconnection._Reconnection__onOpened (Runtime class dictionary)
- websocket.client._Reconnection - **DECLARES_METHOD** -> websocket.client._Reconnection._Reconnection__onFailed (Runtime class dictionary)
- websocket.client._Reconnection - **DECLARES_METHOD** -> websocket.client._Reconnection.clear (Runtime class dictionary)
- websocket.client._Reconnection - **DECLARES_METHOD** -> websocket.client._Reconnection.init (Runtime class dictionary)
- websocket.client._Reconnection - **DECLARES_METHOD** -> websocket.client._Reconnection._Reconnection__onClosed (Runtime class dictionary)
- websocket.client._Reconnection - **DECLARES_METHOD** -> websocket.client._Reconnection._Reconnection__doNextOpen (Runtime class dictionary)
- websocket.client.ConnectionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- websocket.client.ConnectionStatus - **DECLARES_METHOD** -> websocket.client.ConnectionStatus._member_type_ (Runtime class dictionary)
- websocket.client - **IMPORTS** -> gui.shared.utils.backoff (Runtime module namespace reference)
- websocket.client - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- websocket.client.Client - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- websocket.client.Client - **DECLARES_PROPERTY** -> websocket.client.Client.status (Runtime property descriptor)
- websocket.client.Client - **DECLARES_METHOD** -> websocket.client.Client._Client__clearReconnection (Runtime class dictionary)
- websocket.client.Client - **DECLARES_METHOD** -> websocket.client.Client.sendText (Runtime class dictionary)
- websocket.client.Client - **DECLARES_PROPERTY** -> websocket.client.Client.url (Runtime property descriptor)
- websocket.client.Client - **DECLARES_METHOD** -> websocket.client.Client.terminate (Runtime class dictionary)
- websocket.client.Client - **DECLARES_PROPERTY** -> websocket.client.Client.isReadyToDestroy (Runtime property descriptor)
- websocket.client.Client - **DECLARES_PROPERTY** -> websocket.client.Client.listener (Runtime property descriptor)
- websocket.client.Client - **DECLARES_PROPERTY** -> websocket.client.Client.raw (Runtime property descriptor)
- websocket.client.Client - **DECLARES_METHOD** -> websocket.client.Client.sendBinary (Runtime class dictionary)
- websocket.client.Client - **DECLARES_METHOD** -> websocket.client.Client.close (Runtime class dictionary)
- websocket.client.Client - **DECLARES_METHOD** -> websocket.client.Client.open (Runtime class dictionary)
- websocket.client.OpCode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- websocket.client.OpCode - **DECLARES_METHOD** -> websocket.client.OpCode._member_type_ (Runtime class dictionary)
- websocket.client - **IMPORTS** -> typing (Runtime module namespace reference)
- websocket.client - **IMPORTS** -> Event (Runtime module namespace reference)
- websocket.client - **IMPORTS** -> BigWorld (Runtime module namespace reference)