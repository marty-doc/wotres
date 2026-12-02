# vehicle_appearance.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/vehicle_appearance.constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:23:18

## Objects

### vehicle_appearance.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/vehicle_appearance/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AppearanceState", 
    "DEFAULT_STICKERS_ALPHA", 
    "DIRT_UPDATE_MIN_TIME", 
    "PERIODIC_UPDATE_TIME", 
    "absolute_import", 
    "enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_appearance.constants.AppearanceState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVATED", 
    "COMPONENTS_CREATED", 
    "CONSTRUCTED", 
    "CREATED", 
    "DEACTIVATED", 
    "DESTROYED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_appearance.constants.AppearanceState._member_type_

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
  "owner_class": "vehicle_appearance.constants.AppearanceState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### vehicle_appearance.constants.DEFAULT_STICKERS_ALPHA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling, Vehicles

### vehicle_appearance.constants.DIRT_UPDATE_MIN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicle_appearance.constants.PERIODIC_UPDATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling, Vehicles

## Relationships

- vehicle_appearance.constants.AppearanceState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicle_appearance.constants.AppearanceState - **DECLARES_METHOD** -> vehicle_appearance.constants.AppearanceState._member_type_ (Runtime class dictionary)
- vehicle_appearance.constants - **IMPORTS** -> enum (Runtime module namespace reference)