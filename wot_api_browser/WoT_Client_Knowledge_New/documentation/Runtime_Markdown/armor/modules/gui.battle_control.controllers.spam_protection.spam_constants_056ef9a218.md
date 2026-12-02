# gui.battle_control.controllers.spam_protection.spam_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.battle_control.controllers.spam_protection.spam_constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:04:15

## Objects

### gui.battle_control.controllers.spam_protection.spam_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/spam_protection/spam_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_COOLDOWN", 
    "IntEnum", 
    "SPAM_COOLDOWNS", 
    "SpamEvents", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.spam_constants.DEFAULT_COOLDOWN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.spam_constants.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.spam_constants.IntEnum._member_type_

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
  "owner_class": "gui.battle_control.controllers.spam_protection.spam_constants.IntEnum"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALLY_HIT_MESSAGE", 
    "AUTO_SHOOT_TRACER_SOUND", 
    "FULLSCREEN_EFFECT", 
    "MARKERS_HIT_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents._member_type_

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
  "owner_class": "gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents - **DECLARES_METHOD** -> gui.battle_control.controllers.spam_protection.spam_constants.SpamEvents._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.spam_constants.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.spam_constants.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.spam_constants.IntEnum - **DECLARES_METHOD** -> gui.battle_control.controllers.spam_protection.spam_constants.IntEnum._member_type_ (Runtime class dictionary)