# uilogging.base.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.base.logger
- **Objects:** 37
- **Updated:** 2026-12-02 11:23:11

## Objects

### uilogging.base.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/base/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "FlowLogger", 
    "IUILoggingCore", 
    "LOGGERS_TYPING", 
    "LogLevels", 
    "MetricsLogger", 
    "_BaseLogger", 
    "_logger", 
    "absolute_import", 
    "createPartnerID", 
    "dependency", 
    "ifUILoggingEnabled", 
    "logging", 
    "noexcept", 
    "typing", 
    "uuid", 
    "wraps"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.FlowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.FlowLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.FlowLogger"
}

### uilogging.base.logger.FlowLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.FlowLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.FlowLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.FlowLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

### uilogging.base.logger.IUILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.IUILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.LOGGERS_TYPING

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.LogLevels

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

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.base.logger.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.MetricsLogger"
}

### uilogging.base.logger.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.base.logger.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.base.logger._BaseLogger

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

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger._log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger._logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger._logOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger._stopAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger.disabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger.resumeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger.startAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._BaseLogger.suspendAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.base.logger._BaseLogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger._logger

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

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.createPartnerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.ifUILoggingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.base.logger.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- uilogging.base.logger.FlowLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.base.logger.FlowLogger - **DECLARES_METHOD** -> uilogging.base.logger.FlowLogger.log (Runtime class dictionary)
- uilogging.base.logger.FlowLogger - **DECLARES_METHOD** -> uilogging.base.logger.FlowLogger.logOnce (Runtime class dictionary)
- uilogging.base.logger.FlowLogger - **DECLARES_METHOD** -> uilogging.base.logger.FlowLogger.stopAction (Runtime class dictionary)
- uilogging.base.logger - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.base.logger - **IMPORTS** -> uuid (Runtime module namespace reference)
- uilogging.base.logger.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.log (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.send (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.fini (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.start (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.init (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.ensureSession (Runtime class dictionary)
- uilogging.base.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.base.logger.IUILoggingCore.logImmediately (Runtime class dictionary)
- uilogging.base.logger - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.base.logger - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.base.logger.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.base.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.base.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.base.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.base.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.base.logger.MetricsLogger - **DECLARES_METHOD** -> uilogging.base.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.base.logger - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.base.logger.LogLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.base.logger._BaseLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger.reset (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger._logImmediately (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger.suspendAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_PROPERTY** -> uilogging.base.logger._BaseLogger.disabled (Runtime property descriptor)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger.startAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger.ensureSession (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger._stopAction (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger._log (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger._logOnce (Runtime class dictionary)
- uilogging.base.logger._BaseLogger - **DECLARES_METHOD** -> uilogging.base.logger._BaseLogger.resumeAction (Runtime class dictionary)
- uilogging.base.logger - **IMPORTS** -> BigWorld (Runtime module namespace reference)