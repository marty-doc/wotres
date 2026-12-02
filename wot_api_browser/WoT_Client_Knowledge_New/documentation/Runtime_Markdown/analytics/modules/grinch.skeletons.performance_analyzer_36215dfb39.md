# grinch.skeletons.performance_analyzer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/grinch.skeletons.performance_analyzer
- **Objects:** 21
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.skeletons.performance_analyzer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/skeletons/performance_analyzer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT_PERFORMANCE_GROUP_LIMITS", 
    "HARDWARE_SCORE_PARAMS", 
    "IGameController", 
    "IPerformanceAnalyzer", 
    "IntEnum", 
    "LimitType", 
    "PerformanceGroup", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.HARDWARE_SCORE_PARAMS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Entities and Components, Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController"
}

**Additional Topics:** Animation, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IPerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.skeletons.performance_analyzer.IPerformanceAnalyzer"
}

**Additional Topics:** Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IntEnum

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

**Additional Topics:** Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.IntEnum._member_type_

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
  "owner_class": "grinch.skeletons.performance_analyzer.IntEnum"
}

**Additional Topics:** Animation, Equipment and Consumables, Localization and Text

### grinch.skeletons.performance_analyzer.LimitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### grinch.skeletons.performance_analyzer.LimitType._member_type_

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
  "owner_class": "grinch.skeletons.performance_analyzer.LimitType"
}

**Additional Topics:** Animation, Equipment and Consumables, Localization and Text

### grinch.skeletons.performance_analyzer.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK", 
    "VERY_HIGH_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

## Relationships

- grinch.skeletons.performance_analyzer.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onLobbyStarted (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.fini (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.init (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onConnected (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onServerReplayExiting (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onDisconnected (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onServerReplayEntering (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IGameController.onLobbyInited (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IPerformanceAnalyzer - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IPerformanceAnalyzer - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.HARDWARE_SCORE_PARAMS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.LimitType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.LimitType - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.LimitType._member_type_ (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IntEnum - **DECLARES_METHOD** -> grinch.skeletons.performance_analyzer.IntEnum._member_type_ (Runtime class dictionary)
- grinch.skeletons.performance_analyzer - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.skeletons.performance_analyzer.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)