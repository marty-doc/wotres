# battle_results.random

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_results.random
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:31

## Objects

### battle_results.random

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_results/random.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "Rating", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.random.ENTRY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_results.random.Rating

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BETTER", 
    "NONE", 
    "USUAL", 
    "WORSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_results.random.Rating._member_type_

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
  "owner_class": "battle_results.random.Rating"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

## Relationships

- battle_results.random.Rating - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- battle_results.random.Rating - **DECLARES_METHOD** -> battle_results.random.Rating._member_type_ (Runtime class dictionary)