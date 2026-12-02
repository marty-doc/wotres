# uilogging.performance.battle.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/uilogging.performance.battle.loggers
- **Objects:** 43
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.performance.battle.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/performance/battle/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleMetricsLogger", 
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "Features", 
    "Groups", 
    "IStatisticsCollector", 
    "LogActions", 
    "Logger", 
    "_BaseBattleMetricsLogger", 
    "_ClientSessionLogger", 
    "_ClientSystemLogger", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getClientSessionID", 
    "iteritems", 
    "logging", 
    "noexcept", 
    "typing"
  ]
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.BattleMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log", 
    "statsCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.BattleMetricsLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.BattleMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.BattleMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.BattleMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Features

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

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Features"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Groups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "SESSION", 
    "SYSTEM", 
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

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Groups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Groups"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Battle Logic, Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.battle.loggers.IStatisticsCollector"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers.LogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "SPACE_DONE", 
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

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.LogActions"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger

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

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger._log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger._logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger._logOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger._stopAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger.disabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger.resumeAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger.startAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.Logger.suspendAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers.Logger"
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers._BaseBattleMetricsLogger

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

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers._BaseBattleMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.loggers._BaseBattleMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.performance.battle.loggers._ClientSessionLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "uilogging.performance.battle.loggers._BaseBattleMetricsLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Client-Server Communication, Equipment and Consumables

### uilogging.performance.battle.loggers._ClientSystemLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "uilogging.performance.battle.loggers._BaseBattleMetricsLogger"
  ]
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Client-Server Communication, Equipment and Consumables

### uilogging.performance.battle.loggers._logger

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

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.getClientSessionID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Client-Server Communication, Equipment and Consumables

### uilogging.performance.battle.loggers.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

### uilogging.performance.battle.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Battle Logic, Equipment and Consumables

## Relationships

- uilogging.performance.battle.loggers._ClientSystemLogger - **INHERITS** -> uilogging.performance.battle.loggers._BaseBattleMetricsLogger (Runtime class __bases__)
- uilogging.performance.battle.loggers.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.reset (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.getStatistics (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.stop (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_PROPERTY** -> uilogging.performance.battle.loggers.IStatisticsCollector.update (Runtime property descriptor)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.getSessionData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.fini (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.start (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.init (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- uilogging.performance.battle.loggers.IStatisticsCollector - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- uilogging.performance.battle.loggers.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.loggers.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.loggers.LogActions - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.LogActions._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.performance.battle.loggers.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.loggers.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.loggers.Features - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Features._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.loggers._ClientSessionLogger - **INHERITS** -> uilogging.performance.battle.loggers._BaseBattleMetricsLogger (Runtime class __bases__)
- uilogging.performance.battle.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.performance.battle.loggers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.performance.battle.loggers.BattleMetricsLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.loggers.BattleMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.BattleMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.battle.loggers.BattleMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.BattleMetricsLogger.initialize (Runtime class dictionary)
- uilogging.performance.battle.loggers._BaseBattleMetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.performance.battle.loggers._BaseBattleMetricsLogger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers._BaseBattleMetricsLogger.log (Runtime class dictionary)
- uilogging.performance.battle.loggers.Groups - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.loggers.Groups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.loggers.Groups - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Groups._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.loggers - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.performance.battle.loggers.Logger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger.reset (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger._logImmediately (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger.suspendAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_PROPERTY** -> uilogging.performance.battle.loggers.Logger.disabled (Runtime property descriptor)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger.startAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger.ensureSession (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger._stopAction (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger._log (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger._logOnce (Runtime class dictionary)
- uilogging.performance.battle.loggers.Logger - **DECLARES_METHOD** -> uilogging.performance.battle.loggers.Logger.resumeAction (Runtime class dictionary)
- uilogging.performance.battle.loggers - **IMPORTS** -> BigWorld (Runtime module namespace reference)