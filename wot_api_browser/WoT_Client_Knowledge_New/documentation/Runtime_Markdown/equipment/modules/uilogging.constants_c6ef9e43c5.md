# uilogging.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.constants
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CommonLogActions", 
    "DEFAULT_LOGGER_NAME", 
    "Enum", 
    "InputLogActions", 
    "LogLevels", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.CommonLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "KEYDOWN", 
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

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.CommonLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.constants.CommonLogActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.Enum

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

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.constants.InputLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "TRIGGERED", 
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

**Additional Topics:** Controls and Input, Logging and Diagnostics

### uilogging.constants.InputLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.constants.InputLogActions"
}

**Additional Topics:** Controls and Input, Logging and Diagnostics

### uilogging.constants.LogLevels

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

**Additional Topics:** Logging and Diagnostics

## Relationships

- uilogging.constants.InputLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.constants.InputLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.constants.InputLogActions - **DECLARES_METHOD** -> uilogging.constants.InputLogActions._member_type_ (Runtime class dictionary)
- uilogging.constants.LogLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.constants.Enum - **DECLARES_METHOD** -> uilogging.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.constants.Enum - **DECLARES_METHOD** -> uilogging.constants.Enum._convert (Runtime class dictionary)
- uilogging.constants.CommonLogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.constants.CommonLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.constants.CommonLogActions - **DECLARES_METHOD** -> uilogging.constants.CommonLogActions._member_type_ (Runtime class dictionary)