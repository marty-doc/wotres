# story_mode_common.story_mode_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode_common.story_mode_constants
- **Objects:** 43
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.story_mode_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/story_mode_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "AwarenessState", 
    "BATTLES_LIMIT_KEY", 
    "ConstInjector", 
    "DEFAULT_BATTLES_LIMIT", 
    "DEFAULT_SPAWN_GROUP", 
    "DISABLE_REGULAR_OPERATIONS", 
    "DISTRACTION_ABILITY", 
    "EQUIPMENT_STAGES", 
    "EXTENSION_NAME", 
    "EventMissionSelector", 
    "LOGGER_NAME", 
    "LONG_INT_HALF_SHIFT", 
    "MM_STORY_MODE_STATS", 
    "MM_STORY_MODE_STATS_KEY", 
    "MissionId", 
    "MissionLockCondition", 
    "MissionType", 
    "MissionsDifficulty", 
    "PLAYER_TEAM", 
    "PRIORITY", 
    "PROGRESS_PDATA_KEY", 
    "RECON_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY_HARD", 
    "SM_CONGRATULATIONS_MESSAGE", 
    "STORY_MODE_AB_FEATURE", 
    "STORY_MODE_BONUS_TYPES", 
    "STORY_MODE_GUI_TYPE_BY_BONUS_TYPE", 
    "STORY_MODE_PDATA_KEY", 
    "TaskId", 
    "VEHICLE_BUNKER_TURRET_TAG", 
    "absolute_import", 
    "constants", 
    "enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### story_mode_common.story_mode_constants.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### story_mode_common.story_mode_constants.AwarenessState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NOT_SPOTTED", 
    "SPOTTED", 
    "SPOTTING", 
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

### story_mode_common.story_mode_constants.AwarenessState._member_type_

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
  "owner_class": "story_mode_common.story_mode_constants.AwarenessState"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode_common.story_mode_constants.BATTLES_LIMIT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stats/story_mode/battlesLimit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### story_mode_common.story_mode_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode_common.story_mode_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.DEFAULT_BATTLES_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### story_mode_common.story_mode_constants.DEFAULT_SPAWN_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.DISABLE_REGULAR_OPERATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

disableRegularOperations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.DISTRACTION_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_distraction_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.EXTENSION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.EventMissionSelector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "DEFAULT", 
    "WITH_UNLOCK_MISSION", 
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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode_common.story_mode_constants.EventMissionSelector._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.EventMissionSelector"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode_common.story_mode_constants.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### story_mode_common.story_mode_constants.LONG_INT_HALF_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.MM_STORY_MODE_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "AVG_WAIT_TIME_KEY", 
    "BATTLES_COUNT_KEY", 
    "PLAYERS_COUNT_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.MM_STORY_MODE_STATS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stats/story_mode/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.MissionId._member_type_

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
  "owner_class": "story_mode_common.story_mode_constants.MissionId"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode_common.story_mode_constants.MissionLockCondition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "BY_MISSION", 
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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.MissionLockCondition._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.MissionLockCondition"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.MissionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.MissionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.MissionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.MissionsDifficulty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.MissionsDifficulty._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.story_mode_constants.MissionsDifficulty"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.story_mode_constants.PLAYER_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.PRIORITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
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

### story_mode_common.story_mode_constants.PRIORITY._member_type_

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
  "owner_class": "story_mode_common.story_mode_constants.PRIORITY"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode_common.story_mode_constants.PROGRESS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

progress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.SCC_AIRSTRIKE_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_scc_airstrike

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.SCC_AIRSTRIKE_ABILITY_HARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_scc_airstrike_hard

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.SM_CONGRATULATIONS_MESSAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

StoryModeCongratulationsMessage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.STORY_MODE_AB_FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

storyMode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.STORY_MODE_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

storyMode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.story_mode_constants.TaskId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ONE", 
    "THREE", 
    "TWO", 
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

### story_mode_common.story_mode_constants.TaskId._member_type_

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
  "owner_class": "story_mode_common.story_mode_constants.TaskId"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode_common.story_mode_constants.VEHICLE_BUNKER_TURRET_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

bunkerTurret

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicles

## Relationships

- story_mode_common.story_mode_constants.MissionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionType - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.MissionType._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- story_mode_common.story_mode_constants.MM_STORY_MODE_STATS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionLockCondition - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionLockCondition - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionLockCondition - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.MissionLockCondition._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.story_mode_constants.ConstInjector - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.ConstInjector._isEligible (Runtime class dictionary)
- story_mode_common.story_mode_constants.ConstInjector - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.ConstInjector.inject (Runtime class dictionary)
- story_mode_common.story_mode_constants.ConstInjector - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- story_mode_common.story_mode_constants.AwarenessState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.AwarenessState - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.AwarenessState._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- story_mode_common.story_mode_constants.EQUIPMENT_STAGES - **INHERITS** -> constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode_common.story_mode_constants.EQUIPMENT_STAGES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode_common.story_mode_constants.PRIORITY - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.PRIORITY - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.PRIORITY._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants.MissionsDifficulty - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionsDifficulty - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionsDifficulty - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.MissionsDifficulty._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants.EventMissionSelector - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.EventMissionSelector - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.EventMissionSelector - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.EventMissionSelector._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants.TaskId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.TaskId - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.TaskId._member_type_ (Runtime class dictionary)
- story_mode_common.story_mode_constants.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionId - **DECLARES_METHOD** -> story_mode_common.story_mode_constants.MissionId._member_type_ (Runtime class dictionary)