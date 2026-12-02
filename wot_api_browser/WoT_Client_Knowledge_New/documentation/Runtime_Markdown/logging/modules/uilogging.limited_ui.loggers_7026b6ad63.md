# uilogging.limited_ui.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.limited_ui.loggers
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.limited_ui.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/limited_ui/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FEATURE", 
    "LimitedUILogActions", 
    "LimitedUILogger", 
    "MetricsLogger", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.limited_ui.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

limited_ui

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.limited_ui.loggers.LimitedUILogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CLICK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.limited_ui.loggers.LimitedUILogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.loggers.LimitedUILogActions"
}

**Additional Topics:** Equipment and Consumables

### uilogging.limited_ui.loggers.LimitedUILogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickOnce"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.limited_ui.loggers.LimitedUILogger.handleClickOnce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, parentScreen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.loggers.LimitedUILogger"
}

**Additional Topics:** Equipment and Consumables

### uilogging.limited_ui.loggers.MetricsLogger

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

### uilogging.limited_ui.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.loggers.MetricsLogger"
}

### uilogging.limited_ui.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### uilogging.limited_ui.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.limited_ui.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

## Relationships

- uilogging.limited_ui.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.limited_ui.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.limited_ui.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.limited_ui.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.limited_ui.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.limited_ui.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.limited_ui.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.limited_ui.loggers - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.limited_ui.loggers.LimitedUILogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.limited_ui.loggers.LimitedUILogger - **DECLARES_METHOD** -> uilogging.limited_ui.loggers.LimitedUILogger.handleClickOnce (Runtime class dictionary)
- uilogging.limited_ui.loggers.LimitedUILogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.limited_ui.loggers.LimitedUILogActions - **DECLARES_METHOD** -> uilogging.limited_ui.loggers.LimitedUILogActions._member_type_ (Runtime class dictionary)