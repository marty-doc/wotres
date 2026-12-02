# uilogging.performance.hangar.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/uilogging.performance.hangar.loggers
- **Objects:** 33
- **Updated:** 2026-12-02 11:23:15

## Objects

### uilogging.performance.hangar.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/performance/hangar/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Features", 
    "Groups", 
    "HangarMetricsLogger", 
    "LogActions", 
    "Logger", 
    "_BaseHangarMetricsLogger", 
    "_HangarSpaceMetricsLogger", 
    "_HangarViewsMetricsLogger", 
    "_logger", 
    "absolute_import", 
    "createPartnerID", 
    "getClientSessionID", 
    "logging", 
    "noexcept", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "METRICS", 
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

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Features"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Groups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "SPACE", 
    "VIEWS", 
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

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Groups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Groups"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.HangarMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.HangarMetricsLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.HangarMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.HangarMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.HangarMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.hangar.loggers.LogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "SPACE_DISPOSED", 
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

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.LogActions"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger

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

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger._log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger._logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger._logOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger._stopAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger.disabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger.resumeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger.startAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.Logger.suspendAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers._BaseHangarMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers._BaseHangarMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers._BaseHangarMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "uilogging.performance.hangar.loggers._BaseHangarMetricsLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.hangar.loggers._HangarViewsMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "log"
  ], 
  "bases": [
    "uilogging.performance.hangar.loggers._BaseHangarMetricsLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.performance.hangar.loggers._HangarViewsMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.loggers._HangarViewsMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.hangar.loggers._logger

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

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.createPartnerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.getClientSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, Hangar and Garage

### uilogging.performance.hangar.loggers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- uilogging.performance.hangar.loggers.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.loggers.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.loggers.LogActions - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.LogActions._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.loggers.HangarMetricsLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.hangar.loggers.HangarMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.HangarMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers.HangarMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.HangarMetricsLogger.initialize (Runtime class dictionary)
- uilogging.performance.hangar.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.performance.hangar.loggers.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Features - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Features._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger - **INHERITS** -> uilogging.performance.hangar.loggers._BaseHangarMetricsLogger (Runtime class __bases__)
- uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers._HangarSpaceMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.performance.hangar.loggers._HangarViewsMetricsLogger - **INHERITS** -> uilogging.performance.hangar.loggers._BaseHangarMetricsLogger (Runtime class __bases__)
- uilogging.performance.hangar.loggers._HangarViewsMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers._HangarViewsMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers._BaseHangarMetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.performance.hangar.loggers._BaseHangarMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers._BaseHangarMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.hangar.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.performance.hangar.loggers.Groups - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Groups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Groups - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Groups._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger.reset (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger._logImmediately (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger.suspendAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_PROPERTY** -> uilogging.performance.hangar.loggers.Logger.disabled (Runtime property descriptor)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger.startAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger.ensureSession (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger._stopAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger._log (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger._logOnce (Runtime class dictionary)
- uilogging.performance.hangar.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.hangar.loggers.Logger.resumeAction (Runtime class dictionary)
- uilogging.performance.hangar.loggers - **IMPORTS** -> BigWorld (Runtime module namespace reference)