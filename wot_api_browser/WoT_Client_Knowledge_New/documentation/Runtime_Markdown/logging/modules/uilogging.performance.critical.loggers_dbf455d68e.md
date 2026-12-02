# uilogging.performance.critical.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.performance.critical.loggers
- **Objects:** 25
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.performance.critical.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/performance/critical/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Features", 
    "Groups", 
    "LogActions", 
    "Logger", 
    "MemoryCriticalLogger", 
    "_logger", 
    "absolute_import", 
    "getClientSessionID", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MEMORY_CRITICAL", 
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

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Features"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Groups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT", 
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

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Groups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Groups"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.LogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MEMORY_CRITICAL_EVENT", 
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

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.LogActions"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_core", 
    "_feature", 
    "_group", 
    "_log", 
    "_logImmediately", 
    "_logOnce", 
    "_logOnceSet", 
    "_stopAction", 
    "_suspendedActions", 
    "_timedActions", 
    "disabled", 
    "ensureSession", 
    "reset", 
    "resumeAction", 
    "startAction", 
    "suspendAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger._log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger._logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger._logOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger._stopAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger.disabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger.resumeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger.startAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.Logger.suspendAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.Logger"
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.MemoryCriticalLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "initialize", 
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.MemoryCriticalLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.MemoryCriticalLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
}

### uilogging.performance.critical.loggers._logger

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

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.getClientSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### uilogging.performance.critical.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Damage and Destruction, Equipment and Consumables

## Relationships

- uilogging.performance.critical.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.performance.critical.loggers.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.loggers.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.loggers.Features - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Features._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.performance.critical.loggers.MemoryCriticalLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.performance.critical.loggers.MemoryCriticalLogger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.MemoryCriticalLogger.log (Runtime class dictionary)
- uilogging.performance.critical.loggers.MemoryCriticalLogger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.MemoryCriticalLogger.initialize (Runtime class dictionary)
- uilogging.performance.critical.loggers.Groups - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.loggers.Groups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.loggers.Groups - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Groups._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.loggers.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.loggers.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.loggers.LogActions - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.LogActions._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger.reset (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger._logImmediately (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger.suspendAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_PROPERTY** -> uilogging.performance.critical.loggers.Logger.disabled (Runtime property descriptor)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger.startAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger.ensureSession (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger._stopAction (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger._log (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger._logOnce (Runtime class dictionary)
- uilogging.performance.critical.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.critical.loggers.Logger.resumeAction (Runtime class dictionary)
- uilogging.performance.critical.loggers - **IMPORTS** -> BigWorld (Runtime module namespace reference)