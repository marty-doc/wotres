# gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:00:51

## Objects

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "POI_CONSTS", 
    "POI_STATUS_UI_MAPPING", 
    "POI_TYPE_UI_MAPPING", 
    "PoiStatus", 
    "PoiType", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.POI_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "POI_STATUS_ACTIVE", 
    "POI_STATUS_CAPTURING", 
    "POI_STATUS_COOLDOWN", 
    "POI_TYPE_ARTILLERY", 
    "POI_TYPE_ILLUMINATION_FLARE", 
    "POI_TYPE_RECON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus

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

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType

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

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType._member_type_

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
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.POI_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.points_of_interest.constants.PoiStatus._member_type_ (Runtime class dictionary)