# pve_battle_hud

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/pve_battle_hud
- **Objects:** 33
- **Updated:** 2026-12-02 11:22:30

## Objects

### pve_battle_hud

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/pve_battle_hud.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "Logger", 
    "PVE_HUD_LOGGER_NAME", 
    "PrimaryObjectiveState", 
    "ProgressCounterState", 
    "SecondaryObjectiveState", 
    "WidgetType", 
    "absolute_import", 
    "enum", 
    "getPveHudLogger", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### pve_battle_hud.Logger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_log", 
    "addHandler", 
    "callHandlers", 
    "critical", 
    "debug", 
    "error", 
    "exception", 
    "fatal", 
    "findCaller", 
    "getChild", 
    "getEffectiveLevel", 
    "handle", 
    "info", 
    "isEnabledFor", 
    "log", 
    "makeRecord", 
    "manager", 
    "removeHandler", 
    "root", 
    "setLevel", 
    "warn", 
    "warning"
  ], 
  "bases": [
    "logging.Filterer"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger._log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hdlr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### pve_battle_hud.Logger.callHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### pve_battle_hud.Logger.critical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### pve_battle_hud.Logger.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.exception

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### pve_battle_hud.Logger.fatal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.findCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, suffix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.getEffectiveLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### pve_battle_hud.Logger.makeRecord

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hdlr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### pve_battle_hud.Logger.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.warn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.Logger.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.Logger"
}

**Additional Topics:** Logging and Diagnostics, Equipment and Consumables

### pve_battle_hud.PVE_HUD_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PVEBattleHUD

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### pve_battle_hud.PrimaryObjectiveState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "APPEARANCE", 
    "COUNTDOWN", 
    "FAILURE", 
    "HIDDEN", 
    "INITIAL", 
    "LARGE_TIMER", 
    "LAST_REMIND", 
    "REGULAR", 
    "REMIND", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isCompleted"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### pve_battle_hud.PrimaryObjectiveState._member_type_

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
  "owner_class": "pve_battle_hud.PrimaryObjectiveState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### pve_battle_hud.PrimaryObjectiveState.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "pve_battle_hud.PrimaryObjectiveState"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### pve_battle_hud.ProgressCounterState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPEARANCE", 
    "HIDDEN", 
    "INITIAL", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### pve_battle_hud.ProgressCounterState._member_type_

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
  "owner_class": "pve_battle_hud.ProgressCounterState"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Localization and Text

### pve_battle_hud.SecondaryObjectiveState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "APPEARANCE", 
    "COUNTDOWN", 
    "DISAPPEARANCE", 
    "FAILURE", 
    "HIDDEN", 
    "INITIAL", 
    "REGULAR", 
    "RESTORED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### pve_battle_hud.SecondaryObjectiveState._member_type_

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
  "owner_class": "pve_battle_hud.SecondaryObjectiveState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### pve_battle_hud.WidgetType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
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

### pve_battle_hud.WidgetType._member_type_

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
  "owner_class": "pve_battle_hud.WidgetType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### pve_battle_hud.getPveHudLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- pve_battle_hud - **IMPORTS** -> logging (Runtime module namespace reference)
- pve_battle_hud.WidgetType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.WidgetType - **DECLARES_METHOD** -> pve_battle_hud.WidgetType._member_type_ (Runtime class dictionary)
- pve_battle_hud - **IMPORTS** -> enum (Runtime module namespace reference)
- pve_battle_hud.PrimaryObjectiveState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.PrimaryObjectiveState - **DECLARES_METHOD** -> pve_battle_hud.PrimaryObjectiveState.isCompleted (Runtime class dictionary)
- pve_battle_hud.PrimaryObjectiveState - **DECLARES_METHOD** -> pve_battle_hud.PrimaryObjectiveState._member_type_ (Runtime class dictionary)
- pve_battle_hud.SecondaryObjectiveState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.SecondaryObjectiveState - **DECLARES_METHOD** -> pve_battle_hud.SecondaryObjectiveState._member_type_ (Runtime class dictionary)
- pve_battle_hud.ProgressCounterState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.ProgressCounterState - **DECLARES_METHOD** -> pve_battle_hud.ProgressCounterState._member_type_ (Runtime class dictionary)
- pve_battle_hud.Logger - **INHERITS** -> logging.Filterer (Runtime class __bases__)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.handle (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.setLevel (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.warn (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.findCaller (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.warning (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger._log (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.isEnabledFor (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.getEffectiveLevel (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.makeRecord (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.info (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.exception (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.log (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.addHandler (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.removeHandler (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.callHandlers (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.critical (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.getChild (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.error (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.debug (Runtime class dictionary)
- pve_battle_hud.Logger - **DECLARES_METHOD** -> pve_battle_hud.Logger.fatal (Runtime class dictionary)