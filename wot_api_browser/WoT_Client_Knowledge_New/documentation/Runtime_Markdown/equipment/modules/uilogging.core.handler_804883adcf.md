# uilogging.core.handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.core.handler
- **Objects:** 67
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.core.handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/core/handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_COMPRESSION_LEVEL", 
    "DEFAULT_LOGGER_NAME", 
    "Delayer", 
    "FINAL_FLUSH_TIMEOUT", 
    "FeatureSettings", 
    "FeaturesSettings", 
    "HTTP_DEFAULT_TIMEOUT", 
    "HTTP_OK_STATUS", 
    "HTTP_SESSION_EXPIRED", 
    "HttpHeaders", 
    "LOGS_FORCE_SEND_PERIOD", 
    "LOGS_MAX_QUEUE_SIZE", 
    "LOGS_SEND_PERIOD", 
    "LogHandler", 
    "LogLevels", 
    "LogRecord", 
    "SafeEvent", 
    "Session", 
    "_ifDestroyed", 
    "absolute_import", 
    "base64compat", 
    "binascii", 
    "getWithContext", 
    "grouper", 
    "isPlayerAccount", 
    "json", 
    "partial", 
    "safeCancelCallback", 
    "typing", 
    "wraps", 
    "zlib"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.DEFAULT_COMPRESSION_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Events and Handlers

### uilogging.core.handler.Delayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_call", 
    "_callbackId", 
    "_destroyed", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Timers and Scheduling

### uilogging.core.handler.Delayer._call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Delayer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Timers and Scheduling

### uilogging.core.handler.Delayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Delayer"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics, Timers and Scheduling

### uilogging.core.handler.FINAL_FLUSH_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Timers and Scheduling

### uilogging.core.handler.FeatureSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "enabled", 
    "feature", 
    "loglevel", 
    "params", 
    "verifyLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.FeatureSettings.params

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.FeatureSettings"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.FeatureSettings.verifyLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, log)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.FeatureSettings"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.FeaturesSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "update", 
    "verifyFeature", 
    "verifyLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.FeaturesSettings.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics, Resources and Configuration

### uilogging.core.handler.FeaturesSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rejected, accepted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.FeaturesSettings.verifyFeature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.FeaturesSettings.verifyLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, log)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.FeaturesSettings"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### uilogging.core.handler.HTTP_DEFAULT_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Timers and Scheduling

### uilogging.core.handler.HTTP_OK_STATUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.HTTP_SESSION_EXPIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

498

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.HttpHeaders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AUTH_TOKEN", 
    "CONTENT_TYPE", 
    "USER_ID", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.HttpHeaders._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.HttpHeaders"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LOGS_FORCE_SEND_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

600.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LOGS_MAX_QUEUE_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Matchmaker and Matchmaking

### uilogging.core.handler.LOGS_SEND_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_getSession", 
    "_isPlayer", 
    "_periodicSend", 
    "_receive", 
    "_send", 
    "_startSender", 
    "_stopSender", 
    "_tryToSendBatch", 
    "add", 
    "destroy", 
    "destroyed", 
    "getSessionLifetime", 
    "isFeatureEnabled", 
    "logImmediately", 
    "startSender"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._getSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._periodicSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Timers and Scheduling

### uilogging.core.handler.LogHandler._receive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._send

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._startSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._stopSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler._tryToSendBatch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.destroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.getSessionLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogHandler.startSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogHandler"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_properties", 
    "action", 
    "broken", 
    "feature", 
    "group", 
    "level", 
    "partnerID", 
    "time", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.action

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.broken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.feature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.partnerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.LogRecord.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.LogRecord"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_clear", 
    "_getSessionData", 
    "_isInitialized", 
    "_update", 
    "destroy", 
    "get", 
    "remove", 
    "request", 
    "update", 
    "webController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session._getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session._isInitialized

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.Session.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Missions and Objectives

### uilogging.core.handler.Session.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.handler.Session"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler._ifDestroyed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Localization and Text, Logging and Diagnostics

### uilogging.core.handler.grouper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (iterable, batch)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### uilogging.core.handler.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Logging and Diagnostics

### uilogging.core.handler.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

## Relationships

- uilogging.core.handler.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.FeatureSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.FeatureSettings - **DECLARES_METHOD** -> uilogging.core.handler.FeatureSettings.verifyLog (Runtime class dictionary)
- uilogging.core.handler.FeatureSettings - **DECLARES_PROPERTY** -> uilogging.core.handler.FeatureSettings.params (Runtime property descriptor)
- uilogging.core.handler.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- uilogging.core.handler.LogLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.HttpHeaders - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.core.handler.HttpHeaders - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.core.handler.HttpHeaders - **DECLARES_METHOD** -> uilogging.core.handler.HttpHeaders._member_type_ (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.FeaturesSettings - **DECLARES_METHOD** -> uilogging.core.handler.FeaturesSettings.destroy (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings - **DECLARES_METHOD** -> uilogging.core.handler.FeaturesSettings.verifyFeature (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings - **DECLARES_METHOD** -> uilogging.core.handler.FeaturesSettings.verifyLog (Runtime class dictionary)
- uilogging.core.handler.FeaturesSettings - **DECLARES_METHOD** -> uilogging.core.handler.FeaturesSettings.update (Runtime class dictionary)
- uilogging.core.handler - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- uilogging.core.handler - **IMPORTS** -> zlib (Runtime module namespace reference)
- uilogging.core.handler - **IMPORTS** -> binascii (Runtime module namespace reference)
- uilogging.core.handler - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.core.handler.Session - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session._update (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session.get (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session._clear (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session.request (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session.update (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session.remove (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_PROPERTY** -> uilogging.core.handler.Session._isInitialized (Runtime property descriptor)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session.destroy (Runtime class dictionary)
- uilogging.core.handler.Session - **DECLARES_METHOD** -> uilogging.core.handler.Session._getSessionData (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.LogHandler - **DECLARES_PROPERTY** -> uilogging.core.handler.LogHandler._isPlayer (Runtime property descriptor)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._getSession (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._stopSender (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._periodicSend (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._receive (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler.startSender (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler.isFeatureEnabled (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._startSender (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler.getSessionLifetime (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._tryToSendBatch (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_PROPERTY** -> uilogging.core.handler.LogHandler.destroyed (Runtime property descriptor)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler._send (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler.add (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler.destroy (Runtime class dictionary)
- uilogging.core.handler.LogHandler - **DECLARES_METHOD** -> uilogging.core.handler.LogHandler.logImmediately (Runtime class dictionary)
- uilogging.core.handler - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.core.handler.LogRecord - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.group (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.level (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.feature (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.broken (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.partnerID (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.time (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.handler.LogRecord.action (Runtime property descriptor)
- uilogging.core.handler.LogRecord - **DECLARES_METHOD** -> uilogging.core.handler.LogRecord.toDict (Runtime class dictionary)
- uilogging.core.handler.Delayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.handler.Delayer - **DECLARES_METHOD** -> uilogging.core.handler.Delayer.destroy (Runtime class dictionary)
- uilogging.core.handler.Delayer - **DECLARES_METHOD** -> uilogging.core.handler.Delayer._call (Runtime class dictionary)
- uilogging.core.handler - **IMPORTS** -> BigWorld (Runtime module namespace reference)