# last_stand.gui.shared.utils.performance_analyzer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/last_stand.gui.shared.utils.performance_analyzer
- **Objects:** 13
- **Updated:** 2026-12-02 11:21:36

## Objects

### last_stand.gui.shared.utils.performance_analyzer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/shared/utils/performance_analyzer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_PERFORMANCE_GROUP_LIMITS", 
    "HARDWARE_SCORE_PARAMS", 
    "IntEnum", 
    "LimitType", 
    "PerformanceAnalyzerMixin", 
    "PerformanceGroup", 
    "_logger", 
    "absolute_import", 
    "getGraphicsEngineValue", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer.HARDWARE_SCORE_PARAMS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.utils.performance_analyzer.IntEnum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.shared.utils.performance_analyzer.LimitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer.LimitType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.utils.performance_analyzer.LimitType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PerformanceAnalyzerMixin__analyzeClientSystem", 
    "_PerformanceAnalyzerMixin__performanceGroup", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin._PerformanceAnalyzerMixin__analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupLimitMap, defaultGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.shared.utils.performance_analyzer._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### last_stand.gui.shared.utils.performance_analyzer.getGraphicsEngineValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### last_stand.gui.shared.utils.performance_analyzer.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- last_stand.gui.shared.utils.performance_analyzer - **IMPORTS** -> logging (Runtime module namespace reference)
- last_stand.gui.shared.utils.performance_analyzer.HARDWARE_SCORE_PARAMS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin - **DECLARES_METHOD** -> last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin._PerformanceAnalyzerMixin__analyzeClientSystem (Runtime class dictionary)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin - **DECLARES_METHOD** -> last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin.getPerformanceGroup (Runtime class dictionary)
- last_stand.gui.shared.utils.performance_analyzer.LimitType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.LimitType - **DECLARES_METHOD** -> last_stand.gui.shared.utils.performance_analyzer.LimitType._member_type_ (Runtime class dictionary)
- last_stand.gui.shared.utils.performance_analyzer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.shared.utils.performance_analyzer.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.shared.utils.performance_analyzer.IntEnum - **DECLARES_METHOD** -> last_stand.gui.shared.utils.performance_analyzer.IntEnum._member_type_ (Runtime class dictionary)
- last_stand.gui.shared.utils.performance_analyzer - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.shared.utils.performance_analyzer - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.shared.utils.performance_analyzer.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)