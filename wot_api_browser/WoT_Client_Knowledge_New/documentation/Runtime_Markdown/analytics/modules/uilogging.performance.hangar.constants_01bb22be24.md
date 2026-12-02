# uilogging.performance.hangar.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/uilogging.performance.hangar.constants
- **Objects:** 10
- **Updated:** 2026-12-02 11:23:15

## Objects

### uilogging.performance.hangar.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/performance/hangar/constants.pyc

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Enum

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.constants.Enum"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.constants.Enum"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Features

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.constants.Features"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Groups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "SPACE", 
    "VIEWS", 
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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.Groups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.constants.Groups"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.LogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "SPACE_DISPOSED", 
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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### uilogging.performance.hangar.constants.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.performance.hangar.constants.LogActions"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

## Relationships

- uilogging.performance.hangar.constants.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.constants.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.constants.Features - **DECLARES_METHOD** -> uilogging.performance.hangar.constants.Features._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.constants.Groups - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.constants.Groups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.constants.Groups - **DECLARES_METHOD** -> uilogging.performance.hangar.constants.Groups._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.constants.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.performance.hangar.constants.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.performance.hangar.constants.LogActions - **DECLARES_METHOD** -> uilogging.performance.hangar.constants.LogActions._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.performance.hangar.constants.Enum - **DECLARES_METHOD** -> uilogging.performance.hangar.constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.performance.hangar.constants.Enum - **DECLARES_METHOD** -> uilogging.performance.hangar.constants.Enum._convert (Runtime class dictionary)