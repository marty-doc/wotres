# points_of_interest_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/points_of_interest_shared
- **Objects:** 10
- **Updated:** 2026-12-02 11:22:29

## Objects

### points_of_interest_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/points_of_interest_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ENEMY_VEHICLE_ID", 
    "INT_2_POI_STATUS", 
    "INVALID_TIMESTAMP", 
    "POI_EQUIPMENT_TAG", 
    "PoiBlockReasons", 
    "PoiEquipmentNamesByPoiType", 
    "PoiStatus", 
    "PoiType", 
    "PoiTypesByPoiEquipmentName", 
    "absolute_import", 
    "enum"
  ]
}

### points_of_interest_shared.ENEMY_VEHICLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### points_of_interest_shared.INVALID_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### points_of_interest_shared.POI_EQUIPMENT_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

poiEquipment

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### points_of_interest_shared.PoiBlockReasons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DAMAGE", 
    "EQUIPMENT", 
    "OVERTURNED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest_shared.PoiBlockReasons._member_type_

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
  "owner_class": "points_of_interest_shared.PoiBlockReasons"
}

**Additional Topics:** Localization and Text

### points_of_interest_shared.PoiStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest_shared.PoiStatus._member_type_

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
  "owner_class": "points_of_interest_shared.PoiStatus"
}

**Additional Topics:** Localization and Text

### points_of_interest_shared.PoiType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARTILLERY", 
    "ILLUMINATION_FLARE", 
    "RECON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### points_of_interest_shared.PoiType._member_type_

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
  "owner_class": "points_of_interest_shared.PoiType"
}

**Additional Topics:** Localization and Text

## Relationships

- points_of_interest_shared.PoiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- points_of_interest_shared.PoiType - **DECLARES_METHOD** -> points_of_interest_shared.PoiType._member_type_ (Runtime class dictionary)
- points_of_interest_shared - **IMPORTS** -> enum (Runtime module namespace reference)
- points_of_interest_shared.PoiBlockReasons - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- points_of_interest_shared.PoiBlockReasons - **DECLARES_METHOD** -> points_of_interest_shared.PoiBlockReasons._member_type_ (Runtime class dictionary)
- points_of_interest_shared.PoiStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- points_of_interest_shared.PoiStatus - **DECLARES_METHOD** -> points_of_interest_shared.PoiStatus._member_type_ (Runtime class dictionary)