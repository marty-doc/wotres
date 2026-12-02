# messenger.proto.xmpp.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.logger
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "CLIENT_LOG_AREA", 
    "ClientEventsHandler", 
    "GLOOX_EVENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_LEVEL", 
    "LOG_SOURCE", 
    "LogHandler", 
    "XMPP_EVENT_LOG", 
    "_GlooxLogger", 
    "_IEventLogger", 
    "_getLogFunction", 
    "absolute_import", 
    "g_logOutput", 
    "sendEventToServer", 
    "time", 
    "viewvalues"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.CLIENT_LOG_AREA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.ClientEventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_client", 
    "clear", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.ClientEventsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.ClientEventsHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.ClientEventsHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.ClientEventsHandler"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.GLOOX_EVENT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL", 
    "CONNECTED", 
    "DISCONNECTED", 
    "IQ", 
    "LOG", 
    "LOGIN", 
    "MESSAGE", 
    "MESSAGE_ERROR", 
    "PRESENCE", 
    "PRESENCE_ERROR", 
    "ROSTER_ITEM_REMOVED", 
    "ROSTER_ITEM_SET", 
    "ROSTER_QUERY", 
    "ROSTER_RESULT", 
    "SUBSCRIPTION_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LOG_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEBUG", 
    "ERROR", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LOG_SOURCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CLIENT", 
    "CLIENT_BASE", 
    "COMPONENT", 
    "CONNECTION_BOSH", 
    "CONNECTION_HTTP_PROXY", 
    "CONNECTION_S5_PROXY", 
    "CONNECTION_TCP_BASE", 
    "CONNECTION_TCP_CLIENT", 
    "CONNECTION_TCP_SERVER", 
    "CONNECTION_TLS", 
    "DND", 
    "PARSER", 
    "S5B_MANAGER", 
    "S5_BYTES_STREAM", 
    "UNKNOWN", 
    "USER", 
    "XML_INCOMING", 
    "XML_OUTGOING", 
    "XML_STREAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_LogHandler__handleLog", 
    "_LogHandler__loggers", 
    "clear", 
    "getNames", 
    "logger", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler._LogHandler__handleLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, source, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler.getNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler.logger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.LogHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.XMPP_EVENT_LOG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DISCONNECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger._GlooxLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "messenger.proto.xmpp.logger._IEventLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger._GlooxLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, source, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger._GlooxLogger"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger._IEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger._IEventLogger.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger._IEventLogger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger._IEventLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, source, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.logger._IEventLogger"
}

**Additional Topics:** Logging and Diagnostics, Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.logger._getLogFunction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (output, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.sendEventToServer

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Social Features and Communication

### messenger.proto.xmpp.logger.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

## Relationships

- messenger.proto.xmpp.logger.CLIENT_LOG_AREA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.LOG_LEVEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.ClientEventsHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.logger.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.ClientEventsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.ClientEventsHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.logger.ClientEventsHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.ClientEventsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.LOG_SOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.XMPP_EVENT_LOG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger.LogHandler - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientEventsHandler (Runtime class __bases__)
- messenger.proto.xmpp.logger.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.LogHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.LogHandler.clear (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.LogHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.LogHandler.logger (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.LogHandler.getNames (Runtime class dictionary)
- messenger.proto.xmpp.logger.LogHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.logger.LogHandler._LogHandler__handleLog (Runtime class dictionary)
- messenger.proto.xmpp.logger._GlooxLogger - **INHERITS** -> messenger.proto.xmpp.logger._IEventLogger (Runtime class __bases__)
- messenger.proto.xmpp.logger._GlooxLogger - **DECLARES_METHOD** -> messenger.proto.xmpp.logger._GlooxLogger.log (Runtime class dictionary)
- messenger.proto.xmpp.logger - **IMPORTS** -> time (Runtime module namespace reference)
- messenger.proto.xmpp.logger - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.logger._IEventLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.logger._IEventLogger - **DECLARES_METHOD** -> messenger.proto.xmpp.logger._IEventLogger.clear (Runtime class dictionary)
- messenger.proto.xmpp.logger._IEventLogger - **DECLARES_METHOD** -> messenger.proto.xmpp.logger._IEventLogger.log (Runtime class dictionary)
- messenger.proto.xmpp.logger - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.xmpp.logger.GLOOX_EVENT - **INHERITS** -> __builtin__.object (Runtime class __bases__)