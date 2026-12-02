# holiday_ops.ui_logging.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/holiday_ops.ui_logging.loggers
- **Objects:** 16
- **Updated:** 2026-12-02 11:19:53

## Objects

### holiday_ops.ui_logging.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/ui_logging/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ENVIRONMENT_STATE_MAPPING", 
    "FEATURE", 
    "HOLogActions", 
    "HOLogger", 
    "HOObjects", 
    "HOParentScreens", 
    "HOTowerLogger", 
    "MetricsLogger", 
    "absolute_import", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops_2027

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CLICK", 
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

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.HOLogActions"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "TOWER", 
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

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOObjects._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.HOObjects"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOParentScreens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HANGAR", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.ui_logging.loggers.HOParentScreens._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.HOParentScreens"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.ui_logging.loggers.HOTowerLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logClick"
  ], 
  "bases": [
    "holiday_ops.ui_logging.loggers.HOLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.HOTowerLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.HOTowerLogger"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.ui_logging.loggers.MetricsLogger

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

### holiday_ops.ui_logging.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger"
}

### holiday_ops.ui_logging.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### holiday_ops.ui_logging.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ui_logging.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### holiday_ops.ui_logging.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.ui_logging.loggers.HOParentScreens - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOParentScreens - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOParentScreens - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.HOParentScreens._member_type_ (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.HOTowerLogger - **INHERITS** -> holiday_ops.ui_logging.loggers.HOLogger (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOTowerLogger - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.HOTowerLogger.logClick (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.HOObjects - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOObjects - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOObjects - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.HOObjects._member_type_ (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.MetricsLogger - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.MetricsLogger.log (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.MetricsLogger - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.MetricsLogger - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- holiday_ops.ui_logging.loggers.HOLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.ui_logging.loggers.HOLogActions - **DECLARES_METHOD** -> holiday_ops.ui_logging.loggers.HOLogActions._member_type_ (Runtime class dictionary)