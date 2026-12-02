# game_params_common.scope

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/game_params_common.scope
- **Objects:** 9
- **Updated:** 2026-12-02 11:00:03

## Objects

### game_params_common.scope

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/game_params_common/scope.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CellArenaScopeContext", 
    "GameParamsScopeFlags", 
    "IntEnum", 
    "absolute_import", 
    "cellArenaFilter", 
    "clientFilter", 
    "unique"
  ]
}

### game_params_common.scope.CellArenaScopeContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "bonusCapsOverrides", 
    "bonusType", 
    "gameplayID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Localization and Text

### game_params_common.scope.GameParamsScopeFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### game_params_common.scope.GameParamsScopeFlags._member_type_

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
  "owner_class": "game_params_common.scope.GameParamsScopeFlags"
}

**Additional Topics:** Localization and Text

### game_params_common.scope.IntEnum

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

### game_params_common.scope.IntEnum._member_type_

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
  "owner_class": "game_params_common.scope.IntEnum"
}

**Additional Topics:** Localization and Text

### game_params_common.scope.cellArenaFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### game_params_common.scope.clientFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### game_params_common.scope.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- game_params_common.scope.GameParamsScopeFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- game_params_common.scope.GameParamsScopeFlags - **DECLARES_METHOD** -> game_params_common.scope.GameParamsScopeFlags._member_type_ (Runtime class dictionary)
- game_params_common.scope.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- game_params_common.scope.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- game_params_common.scope.IntEnum - **DECLARES_METHOD** -> game_params_common.scope.IntEnum._member_type_ (Runtime class dictionary)
- game_params_common.scope.CellArenaScopeContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)