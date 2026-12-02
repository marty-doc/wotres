# uilogging.prebattle_highlights.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.prebattle_highlights.loggers
- **Objects:** 28
- **Updated:** 2026-12-02 11:23:15

## Objects

### uilogging.prebattle_highlights.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/prebattle_highlights/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "FEATURE", 
    "MetricsLogger", 
    "NamedTuple", 
    "PBHViewingLogInfo", 
    "PrebattleHighlightsEventLogger", 
    "PrebattleHighlightsLogAction", 
    "PrebattleHighlightsLogKeys", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_logger", 
    "absolute_import", 
    "json", 
    "logging"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

prebattle_highlights

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.MetricsLogger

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

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.MetricsLogger"
}

### uilogging.prebattle_highlights.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PBHViewingLogInfo(sequence_layer, historical_level, was_historical_compliance)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "historical_level", 
    "sequence_layer", 
    "was_historical_compliance"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PBHViewingLogInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PBHViewingLogInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.historical_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.sequence_layer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.was_historical_compliance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.prebattle_highlights.loggers.PBHViewingLogInfo"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "logSkipViewingEvent", 
    "logStartViewingAction", 
    "logStopViewingAction", 
    "logUnfocusClientEvent", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logSkipViewingEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStartViewingAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStopViewingAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logUnfocusClientEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COLLAPSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ESC", 
    "FULLY_VIEWED", 
    "NOT_ENOUGH_TIME", 
    "PBH", 
    "PBH_OUT_OF_FOCUS", 
    "SETTINGS_HISTORICAL", 
    "SETTINGS_PBH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.prebattle_highlights.loggers.Tuple"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### uilogging.prebattle_highlights.loggers._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogKeys._member_type_ (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._make (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._replace (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **DECLARES_PROPERTY** -> uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.historical_level (Runtime property descriptor)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PBHViewingLogInfo._asdict (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **DECLARES_PROPERTY** -> uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.sequence_layer (Runtime property descriptor)
- uilogging.prebattle_highlights.loggers.PBHViewingLogInfo - **DECLARES_PROPERTY** -> uilogging.prebattle_highlights.loggers.PBHViewingLogInfo.was_historical_compliance (Runtime property descriptor)
- uilogging.prebattle_highlights.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsLogAction._member_type_ (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.Tuple - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.Tuple._gorg (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.prebattle_highlights.loggers - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.reset (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStartViewingAction (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logSkipViewingEvent (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logStopViewingAction (Runtime class dictionary)
- uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> uilogging.prebattle_highlights.loggers.PrebattleHighlightsEventLogger.logUnfocusClientEvent (Runtime class dictionary)