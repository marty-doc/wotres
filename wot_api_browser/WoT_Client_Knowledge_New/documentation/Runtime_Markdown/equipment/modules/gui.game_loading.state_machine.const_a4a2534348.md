# gui.game_loading.state_machine.const

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.const
- **Objects:** 17
- **Updated:** 2026-12-02 11:05:43

## Objects

### gui.game_loading.state_machine.const

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/const.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ContentState", 
    "DEFAULT_LOGIN_NEXT_SLIDE_DURATION", 
    "DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC", 
    "DEFAULT_SLIDE_DURATION", 
    "DEFAULT_SLIDE_TRANSITION_DURATION", 
    "DEFAULT_WAITING_TIMEOUT", 
    "GameLoadingStates", 
    "GameLoadingStatesEvents", 
    "LOADING_VIEW_FADE_OUT_DURATION", 
    "MINIMUM_PLAYER_LOADING_PROGRESS_BAR_MAX_VALUE", 
    "TickingMode", 
    "enum", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.ContentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "INVISIBLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.ContentState._member_type_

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
  "owner_class": "gui.game_loading.state_machine.const.ContentState"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_loading.state_machine.const.ContentState.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.const.ContentState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.DEFAULT_LOGIN_NEXT_SLIDE_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.DEFAULT_SLIDE_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.DEFAULT_SLIDE_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.DEFAULT_WAITING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.const.GameLoadingStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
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

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.const.GameLoadingStates"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.GameLoadingStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "LOGOS_SHOWN", 
    "PLAYER_LOADING", 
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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.const.GameLoadingStatesEvents._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.const.GameLoadingStatesEvents"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.const.LOADING_VIEW_FADE_OUT_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.MINIMUM_PLAYER_LOADING_PROGRESS_BAR_MAX_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.const.TickingMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.const.TickingMode._member_type_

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
  "owner_class": "gui.game_loading.state_machine.const.TickingMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Timers and Scheduling

## Relationships

- gui.game_loading.state_machine.const.GameLoadingStatesEvents - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStatesEvents - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStatesEvents - **DECLARES_METHOD** -> gui.game_loading.state_machine.const.GameLoadingStatesEvents._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.const - **IMPORTS** -> enum (Runtime module namespace reference)
- gui.game_loading.state_machine.const.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.const.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.const - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.const.ContentState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.const.ContentState - **DECLARES_METHOD** -> gui.game_loading.state_machine.const.ContentState._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.const.ContentState - **DECLARES_METHOD** -> gui.game_loading.state_machine.const.ContentState.values (Runtime class dictionary)
- gui.game_loading.state_machine.const.TickingMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.const.TickingMode - **DECLARES_METHOD** -> gui.game_loading.state_machine.const.TickingMode._member_type_ (Runtime class dictionary)