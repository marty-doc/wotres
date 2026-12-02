# points_of_interest.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/points_of_interest.components
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:29

## Objects

### points_of_interest.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/points_of_interest/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PoiCaptureBlockerStateComponent", 
    "PoiStateComponent", 
    "PoiStateUIListenerComponent", 
    "PoiStateUpdateMask", 
    "PoiVehicleStateComponent", 
    "absolute_import", 
    "enum", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiCaptureBlockerStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "blockReasons", 
    "id", 
    "poiState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateComponent.invader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateComponent.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateComponent.resetUpdatedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateComponent.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateComponent.updatedFields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "points_of_interest.components.PoiStateComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### points_of_interest.components.PoiStateUIListenerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "listener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### points_of_interest.components.PoiStateUpdateMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ALL", 
    "INVADER", 
    "NONE", 
    "PROGRESS", 
    "STATUS", 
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

### points_of_interest.components.PoiStateUpdateMask._member_type_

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
  "owner_class": "points_of_interest.components.PoiStateUpdateMask"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### points_of_interest.components.PoiVehicleStateComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "id"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- points_of_interest.components.PoiVehicleStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiStateUIListenerComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiCaptureBlockerStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiStateUpdateMask - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- points_of_interest.components.PoiStateUpdateMask - **DECLARES_METHOD** -> points_of_interest.components.PoiStateUpdateMask._member_type_ (Runtime class dictionary)
- points_of_interest.components - **IMPORTS** -> enum (Runtime module namespace reference)
- points_of_interest.components - **IMPORTS** -> typing (Runtime module namespace reference)
- points_of_interest.components.PoiStateComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- points_of_interest.components.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.components.PoiStateComponent.status (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.components.PoiStateComponent.invader (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent - **DECLARES_METHOD** -> points_of_interest.components.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- points_of_interest.components.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.components.PoiStateComponent.updatedFields (Runtime property descriptor)
- points_of_interest.components.PoiStateComponent - **DECLARES_PROPERTY** -> points_of_interest.components.PoiStateComponent.progress (Runtime property descriptor)