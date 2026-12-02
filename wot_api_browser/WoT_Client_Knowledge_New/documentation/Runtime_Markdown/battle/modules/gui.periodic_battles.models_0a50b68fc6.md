# gui.periodic_battles.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.periodic_battles.models
- **Objects:** 53
- **Updated:** 2026-12-02 11:14:47

## Objects

### gui.periodic_battles.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/periodic_battles/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ALERTMESSAGE_CONSTANTS", 
    "AlertData", 
    "CONST_CONTAINER", 
    "Enum", 
    "PERIOD_TO_STANDALONE", 
    "PeriodBorder", 
    "PeriodInfo", 
    "PeriodType", 
    "PrimeTime", 
    "PrimeTimeStatus", 
    "R", 
    "ReprInjector", 
    "_logger", 
    "backport", 
    "collapseIntervals", 
    "findFirst", 
    "first", 
    "logging", 
    "makeTooltip", 
    "partial", 
    "text_styles", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.ALERTMESSAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALERT_MESSAGE_STATE_DEFAULT", 
    "ALERT_MESSAGE_STATE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData._getAlertLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData._getAlertLabelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData._getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData.constructForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.AlertData.packCallbacks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.periodic_battles.models.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.Enum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.Enum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodBorder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TECH_FIELD_FMT", 
    "delta", 
    "setTechName", 
    "techData", 
    "timestamp", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodBorder.delta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodBorder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodBorder.setTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, techName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodBorder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PeriodInfo__addBorderTechName", 
    "_PeriodInfo__buildDates", 
    "_PeriodInfo__buildDeltas", 
    "_PeriodInfo__buildNames", 
    "borders", 
    "cycleBorderLeft", 
    "cycleBorderRight", 
    "defaultDeltaFormatter", 
    "getVO", 
    "leftCycleBorder", 
    "leftSeasonBorder", 
    "now", 
    "periodType", 
    "primeDelta", 
    "rightCycleBorder", 
    "rightSeasonBorder", 
    "seasonBorderLeft", 
    "seasonBorderRight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__addBorderTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, border, techName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, timeFormatter, dateFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDeltas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, deltaFormatter, bordersDeltas)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo.defaultDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (resRoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo.leftCycleBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cycle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo.leftSeasonBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo.rightCycleBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cycle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodInfo.rightSeasonBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PeriodType"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAvailability", 
    "getNextPeriodStart", 
    "getPeriodsActiveForTime", 
    "getPeriodsBetween", 
    "hasAnyPeriods"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTime.getAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, forTime, cycleEnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTime.getNextPeriodStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTime.getPeriodsActiveForTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTime.getPeriodsBetween

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTime.hasAnyPeriods

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.PrimeTime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.periodic_battles.models.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.models.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.periodic_battles.models.collapseIntervals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.periodic_battles.models.partial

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

## Relationships

- gui.periodic_battles.models.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.periodic_battles.models.PeriodType - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodType._member_type_ (Runtime class dictionary)
- gui.periodic_battles.models.ALERTMESSAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.ReprInjector - **DECLARES_METHOD** -> gui.periodic_battles.models.ReprInjector.simple (Runtime class dictionary)
- gui.periodic_battles.models.ReprInjector - **DECLARES_METHOD** -> gui.periodic_battles.models.ReprInjector.withParent (Runtime class dictionary)
- gui.periodic_battles.models - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.periodic_battles.models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.periodic_battles.models - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.periodic_battles.models.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.periodic_battles.models.PrimeTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.PrimeTime - **DECLARES_METHOD** -> gui.periodic_battles.models.PrimeTime.getPeriodsActiveForTime (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime - **DECLARES_METHOD** -> gui.periodic_battles.models.PrimeTime.getAvailability (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime - **DECLARES_METHOD** -> gui.periodic_battles.models.PrimeTime.getNextPeriodStart (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime - **DECLARES_METHOD** -> gui.periodic_battles.models.PrimeTime.hasAnyPeriods (Runtime class dictionary)
- gui.periodic_battles.models.PrimeTime - **DECLARES_METHOD** -> gui.periodic_battles.models.PrimeTime.getPeriodsBetween (Runtime class dictionary)
- gui.periodic_battles.models - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.periodic_battles.models.PeriodBorder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.PeriodBorder - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodBorder.delta (Runtime class dictionary)
- gui.periodic_battles.models.PeriodBorder - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodBorder.setTechName (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.periodic_battles.models.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.periodic_battles.models.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.periodic_battles.models.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.periodic_battles.models.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.periodic_battles.models.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.periodic_battles.models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.periodic_battles.models.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.periodic_battles.models.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.Enum - **DECLARES_METHOD** -> gui.periodic_battles.models.Enum._member_type_ (Runtime class dictionary)
- gui.periodic_battles.models.Enum - **DECLARES_METHOD** -> gui.periodic_battles.models.Enum._convert (Runtime class dictionary)
- gui.periodic_battles.models - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.periodic_battles.models.AlertData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData.asDict (Runtime class dictionary)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData._getTooltip (Runtime class dictionary)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData._getAlertLabel (Runtime class dictionary)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData.construct (Runtime class dictionary)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData.constructForVehicle (Runtime class dictionary)
- gui.periodic_battles.models.AlertData - **DECLARES_METHOD** -> gui.periodic_battles.models.AlertData.packCallbacks (Runtime class dictionary)
- gui.periodic_battles.models - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.periodic_battles.models.PeriodInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo.leftCycleBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDeltas (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo.getVO (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo.rightCycleBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo.rightSeasonBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo._PeriodInfo__addBorderTechName (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildDates (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo.leftSeasonBorder (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo._PeriodInfo__buildNames (Runtime class dictionary)
- gui.periodic_battles.models.PeriodInfo - **DECLARES_METHOD** -> gui.periodic_battles.models.PeriodInfo.defaultDeltaFormatter (Runtime class dictionary)
- gui.periodic_battles.models.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)