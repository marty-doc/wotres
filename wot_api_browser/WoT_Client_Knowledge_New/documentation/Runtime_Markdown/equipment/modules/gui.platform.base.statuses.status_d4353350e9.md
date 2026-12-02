# gui.platform.base.statuses.status

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.base.statuses.status
- **Objects:** 8
- **Updated:** 2026-12-02 11:14:54

## Objects

### gui.platform.base.statuses.status

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/statuses/status.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Status", 
    "StatusTypes", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.Status

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_data", 
    "_type", 
    "data", 
    "isUndefined", 
    "type", 
    "typeIs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.Status.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.status.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.Status.isUndefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.status.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.Status.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.statuses.status.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.Status.typeIs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.status.Status"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.StatusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.platform.base.statuses.status.StatusTypes._member_type_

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
  "owner_class": "gui.platform.base.statuses.status.StatusTypes"
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

## Relationships

- gui.platform.base.statuses.status.Status - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.status.Status - **DECLARES_PROPERTY** -> gui.platform.base.statuses.status.Status.data (Runtime property descriptor)
- gui.platform.base.statuses.status.Status - **DECLARES_METHOD** -> gui.platform.base.statuses.status.Status.typeIs (Runtime class dictionary)
- gui.platform.base.statuses.status.Status - **DECLARES_PROPERTY** -> gui.platform.base.statuses.status.Status.type (Runtime property descriptor)
- gui.platform.base.statuses.status.Status - **DECLARES_PROPERTY** -> gui.platform.base.statuses.status.Status.isUndefined (Runtime property descriptor)
- gui.platform.base.statuses.status - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.statuses.status.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.status.StatusTypes - **DECLARES_METHOD** -> gui.platform.base.statuses.status.StatusTypes._member_type_ (Runtime class dictionary)