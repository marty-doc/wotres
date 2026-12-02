# uilogging.mods_statistic.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.mods_statistic.logger
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.mods_statistic.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/mods_statistic/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Logger", 
    "ModsStatisticLogger", 
    "_logger", 
    "absolute_import", 
    "iteritems", 
    "json", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger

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

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger._log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger._logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger._logOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger._stopAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger.disabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger.resumeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger.startAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.Logger.suspendAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.Logger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.ModsStatisticLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ACTION", 
    "FEATURE_NAME", 
    "GROUP_NAME", 
    "MAX_JSON_STR_LEN", 
    "MD5_LEN", 
    "_ModsStatisticLogger__alreadyLogged", 
    "log"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.ModsStatisticLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.mods_statistic.logger.ModsStatisticLogger"
}

### uilogging.mods_statistic.logger._logger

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

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.mods_statistic.logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

## Relationships

- uilogging.mods_statistic.logger - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.mods_statistic.logger - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.mods_statistic.logger - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.mods_statistic.logger.Logger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger.reset (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger._logImmediately (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger.suspendAction (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_PROPERTY** -> uilogging.mods_statistic.logger.Logger.disabled (Runtime property descriptor)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger.startAction (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger.ensureSession (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger._stopAction (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger._log (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger._logOnce (Runtime class dictionary)
- uilogging.mods_statistic.logger.Logger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.Logger.resumeAction (Runtime class dictionary)
- uilogging.mods_statistic.logger.ModsStatisticLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.mods_statistic.logger.ModsStatisticLogger - **DECLARES_METHOD** -> uilogging.mods_statistic.logger.ModsStatisticLogger.log (Runtime class dictionary)
- uilogging.mods_statistic.logger - **IMPORTS** -> BigWorld (Runtime module namespace reference)