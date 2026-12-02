# uilogging.performance.battle.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/uilogging.performance.battle.constants
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:14

## Objects

### uilogging.performance.battle.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/performance/battle/constants.pyc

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Enum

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.constants.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.constants.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Features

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.constants.Features"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Groups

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.Groups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.constants.Groups"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.LogActions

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### uilogging.performance.battle.constants.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.battle.constants.LogActions"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

## Relationships

- uilogging.performance.battle.constants.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.constants.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.constants.Features - **DECLARES_METHOD** -> uilogging.performance.battle.constants.Features._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.constants.Groups - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.constants.Groups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.constants.Groups - **DECLARES_METHOD** -> uilogging.performance.battle.constants.Groups._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.constants.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.battle.constants.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.battle.constants.LogActions - **DECLARES_METHOD** -> uilogging.performance.battle.constants.LogActions._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.battle.constants.Enum - **DECLARES_METHOD** -> uilogging.performance.battle.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.performance.battle.constants.Enum - **DECLARES_METHOD** -> uilogging.performance.battle.constants.Enum._convert (Runtime class dictionary)