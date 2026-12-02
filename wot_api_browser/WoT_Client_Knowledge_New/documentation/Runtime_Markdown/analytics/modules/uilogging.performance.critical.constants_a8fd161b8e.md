# uilogging.performance.critical.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/uilogging.performance.critical.constants
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.performance.critical.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/performance/critical/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "Enum", 
    "Features", 
    "Groups", 
    "LogActions", 
    "absolute_import"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Enum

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.constants.Enum"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.constants.Enum"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MEMORY_CRITICAL", 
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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.constants.Features"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Groups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EVENT", 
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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.Groups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.constants.Groups"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.LogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MEMORY_CRITICAL_EVENT", 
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

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.critical.constants.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.critical.constants.LogActions"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

## Relationships

- uilogging.performance.critical.constants.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.constants.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.constants.Features - **DECLARES_METHOD** -> uilogging.performance.critical.constants.Features._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.constants.Groups - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.constants.Groups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.constants.Groups - **DECLARES_METHOD** -> uilogging.performance.critical.constants.Groups._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.constants.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.critical.constants.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.critical.constants.LogActions - **DECLARES_METHOD** -> uilogging.performance.critical.constants.LogActions._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.critical.constants.Enum - **DECLARES_METHOD** -> uilogging.performance.critical.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.performance.critical.constants.Enum - **DECLARES_METHOD** -> uilogging.performance.critical.constants.Enum._convert (Runtime class dictionary)