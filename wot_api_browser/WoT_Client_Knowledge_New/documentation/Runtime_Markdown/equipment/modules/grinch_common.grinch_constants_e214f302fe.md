# grinch_common.grinch_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_common.grinch_constants
- **Objects:** 75
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.grinch_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/grinch_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "ACTIONS_AWARDING_PROGRESS_POINTS", 
    "ACTIONS_AWARDING_PROGRESS_POINTS_REMAP", 
    "ACTION_AWARDING_GROUPING", 
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_GUI_TYPE", 
    "ASSAULT_VEHICLE_TYPE", 
    "ATTACK_REASON", 
    "BATTLE_FEEDBACK_REASONS_AFTER_DEATH", 
    "BET", 
    "BattleEventTypeInfo", 
    "CAPTURABLE_BASE_MAP_GEOMETRY_ID", 
    "CARRIER_VEHICLE_TYPE", 
    "CLIENT_UNIT_CMD", 
    "CapturablePointNames", 
    "Configs", 
    "ConstInjector", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DART_EXPIRABLE", 
    "DEFENDER_VEHICLE_TYPE", 
    "EXPLOSION_PARAMS", 
    "EventStates", 
    "FREEZER_EXPIRABLE", 
    "GRINCH_CAPTURABLE_POINT_COMPONENT", 
    "GRINCH_INVADER_COMPONENT", 
    "GRINCH_OCCUPANCY_COMPONENT_KEY", 
    "GameSeasonType", 
    "GrinchAbilities", 
    "GrinchClientArenaComponents", 
    "GrinchModeSelectorRewardID", 
    "GrinchOccupancyState", 
    "GrinchOwnershipState", 
    "GrinchShells", 
    "GrinchVehicleClasses", 
    "INVITATION_TYPE", 
    "MISSILE_ABILITY_EQUIPMENT_ID", 
    "MissileExplosionRaycast", 
    "MissileLauncherStatuses", 
    "NETWORK_TOLERANCE", 
    "PLAYER_TEAMS", 
    "PLAYER_VEHICLE_TYPES", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ROSTER_TYPE", 
    "SONAR_EXPIRABLE", 
    "STATS_ACTION_TO_BET_INFO", 
    "SWITCHING_AREA_PERCENTAGE", 
    "StatsActions", 
    "TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY", 
    "TURRET_MINIMUM_ROTATION", 
    "TURRET_SPHERE_COLLIDER_RADIUS", 
    "Teams", 
    "UNIT_MGR_FLAGS", 
    "UnitBase", 
    "VEHICLE_MARKER_UPDATE_TIME", 
    "Y_CENTER_OFFSET_PERCENTAGE", 
    "absolute_import", 
    "arena_bonus_type_caps", 
    "constants", 
    "enum", 
    "grinchVehicleTypeToClass", 
    "namedtuple"
  ]
}

### grinch_common.grinch_constants.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### grinch_common.grinch_constants.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### grinch_common.grinch_constants.ASSAULT_VEHICLE_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

china:Ch48_BZ_75_grinch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### grinch_common.grinch_constants.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "BASE_DEFENDER_BONUS", 
    "BLIZZARD_ABILITY", 
    "DART", 
    "MISSILE_DAMAGE", 
    "RAGE", 
    "REDIRECTED_DAMAGE", 
    "SLAVE_BOT_DAMAGED", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.ATTACK_REASON._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.ATTACK_REASON"
}

### grinch_common.grinch_constants.BET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### grinch_common.grinch_constants.BET.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

### grinch_common.grinch_constants.BET.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

**Additional Topics:** Damage and Destruction

### grinch_common.grinch_constants.BET.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

**Additional Topics:** Detection and Visibility

### grinch_common.grinch_constants.BET.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

### grinch_common.grinch_constants.BET.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

### grinch_common.grinch_constants.BET.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

**Additional Topics:** Damage and Destruction

### grinch_common.grinch_constants.BET.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components

### grinch_common.grinch_constants.BET.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BET"
}

**Additional Topics:** Detection and Visibility

### grinch_common.grinch_constants.BattleEventTypeInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleEventTypeInfo(battleEventType, attackReason)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attackReason", 
    "battleEventType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers

### grinch_common.grinch_constants.BattleEventTypeInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

**Additional Topics:** Battle Logic, Events and Handlers

### grinch_common.grinch_constants.BattleEventTypeInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleEventTypeInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

**Additional Topics:** Battle Logic, Events and Handlers

### grinch_common.grinch_constants.BattleEventTypeInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleEventTypeInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

**Additional Topics:** Battle Logic, Events and Handlers

### grinch_common.grinch_constants.BattleEventTypeInfo.attackReason

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

**Additional Topics:** Battle Logic, Events and Handlers

### grinch_common.grinch_constants.BattleEventTypeInfo.battleEventType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_constants.BattleEventTypeInfo"
}

**Additional Topics:** Battle Logic, Events and Handlers

### grinch_common.grinch_constants.CAPTURABLE_BASE_MAP_GEOMETRY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2028

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### grinch_common.grinch_constants.CARRIER_VEHICLE_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

france:F88_AMX_13_105_grinch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### grinch_common.grinch_constants.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication

### grinch_common.grinch_constants.CapturablePointNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CAPTURABLE_POINT_A", 
    "CAPTURABLE_POINT_B", 
    "CAPTURABLE_POINT_C"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_constants.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.Configs"
}

**Additional Topics:** Resources and Configuration

### grinch_common.grinch_constants.ConstInjector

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

### grinch_common.grinch_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.ConstInjector"
}

### grinch_common.grinch_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### grinch_common.grinch_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.ConstInjector"
}

### grinch_common.grinch_constants.DART_EXPIRABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinch_dart_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.DEFENDER_VEHICLE_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

germany:G89_Leopard1_grinch

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### grinch_common.grinch_constants.EventStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLES_FINISH", 
    "ENDED", 
    "RESUME", 
    "START", 
    "SUSPEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers

### grinch_common.grinch_constants.EventStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.EventStates"
}

**Additional Topics:** Events and Handlers

### grinch_common.grinch_constants.FREEZER_EXPIRABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freezer_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.GRINCH_CAPTURABLE_POINT_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchCapturablePointComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_constants.GRINCH_INVADER_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GrinchInvaderComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_constants.GRINCH_OCCUPANCY_COMPONENT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

grinchCapturePointOccupancyComponent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, User Interface

### grinch_common.grinch_constants.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.GrinchAbilities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.grinch_constants.GrinchClientArenaComponents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_VISUAL_STATE_GO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### grinch_common.grinch_constants.GrinchModeSelectorRewardID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ATTACHMENT_3D", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Progression and Economy

### grinch_common.grinch_constants.GrinchModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.GrinchModeSelectorRewardID"
}

**Additional Topics:** Battle Modes and Scenarios, Progression and Economy

### grinch_common.grinch_constants.GrinchOccupancyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CONTESTED", 
    "EMPTY", 
    "OCCUPIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.GrinchOccupancyState._member_type_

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
  "owner_class": "grinch_common.grinch_constants.GrinchOccupancyState"
}

**Additional Topics:** Localization and Text

### grinch_common.grinch_constants.GrinchOwnershipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CAPTURED", 
    "NEUTRAL", 
    "READY_FOR_RECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.GrinchOwnershipState._member_type_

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
  "owner_class": "grinch_common.grinch_constants.GrinchOwnershipState"
}

**Additional Topics:** Localization and Text

### grinch_common.grinch_constants.GrinchShells

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "SHELL_ASSAULT", 
    "SHELL_CARRIER", 
    "SHELL_SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells

### grinch_common.grinch_constants.GrinchVehicleClasses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ASSAULT", 
    "CARRIER", 
    "DEFENDER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Vehicles

### grinch_common.grinch_constants.GrinchVehicleClasses._member_type_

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
  "owner_class": "grinch_common.grinch_constants.GrinchVehicleClasses"
}

**Additional Topics:** Localization and Text, Vehicles

### grinch_common.grinch_constants.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.MISSILE_ABILITY_EQUIPMENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

22011

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### grinch_common.grinch_constants.MissileExplosionRaycast

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CORE_SIZE", 
    "DEFAULT_EFFICIENCY", 
    "HARD_RADIUS", 
    "H_BORDERS", 
    "IS_ENABLED", 
    "MULTI_RAY_IMPACT", 
    "PENETRATION_THRESHOLD", 
    "RAYCAST_LIMIT", 
    "RESOLUTION", 
    "SINGLE_RAY_IMPACT", 
    "V_BORDERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects

### grinch_common.grinch_constants.MissileLauncherStatuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CANCEL_PREPARING", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "SHOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.MissileLauncherStatuses._member_type_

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
  "owner_class": "grinch_common.grinch_constants.MissileLauncherStatuses"
}

**Additional Topics:** Localization and Text

### grinch_common.grinch_constants.NETWORK_TOLERANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Networking and Protocols

### grinch_common.grinch_constants.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### grinch_common.grinch_constants.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### grinch_common.grinch_constants.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### grinch_common.grinch_constants.SONAR_EXPIRABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sonar_expirable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch_common.grinch_constants.SWITCHING_AREA_PERCENTAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.04

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.StatsActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ALL_PRESENTS_DELIVERY", 
    "BASE_DEFENDER_BONUS", 
    "BIG_PRESENTS_DELIVERY", 
    "BIG_PRESENTS_THEFT", 
    "BIG_PRESENT_CARRIER_KILLED", 
    "CLOSE_RANGE_DAMAGE", 
    "DAMAGE", 
    "DAMAGE_TO_ASSAULT", 
    "DAMAGE_TO_TURRETS", 
    "DAMAGE_TO_VEHICLES_UNDER_SONAR", 
    "DAMAGE_VEHICLES_UNDER_DART", 
    "ENEMY_DETECTION", 
    "FROZEN_KILL", 
    "HEAL", 
    "HIT_ASSIST", 
    "KILL", 
    "KILL_VEHICLE_CARRIER", 
    "KILL_VEHICLE_DEFENDER", 
    "MINI_BASE_CAPTURE", 
    "MINI_BASE_RECAPTURE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "PRESENTS_DELIVERY", 
    "PRESENTS_PICKED_UP", 
    "PRESENTS_STEALTH_THEFT", 
    "PRESENTS_THEFT", 
    "PRESENT_CARRIER_KILLED", 
    "RAGE_DAMAGE", 
    "RAMMING", 
    "RAM_ABILITY_DAMAGE", 
    "SONAR_DAMAGE", 
    "STEALTH_DAMAGE", 
    "TURRET_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_common.grinch_constants.StatsActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_constants.StatsActions"
}

### grinch_common.grinch_constants.TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Battle Interface and HUD, Timers and Scheduling

### grinch_common.grinch_constants.TURRET_MINIMUM_ROTATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.75

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Turrets and Guns

### grinch_common.grinch_constants.TURRET_SPHERE_COLLIDER_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Turrets and Guns

### grinch_common.grinch_constants.Teams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch_common.grinch_constants.Teams._member_type_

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
  "owner_class": "grinch_common.grinch_constants.Teams"
}

**Additional Topics:** Localization and Text

### grinch_common.grinch_constants.UNIT_MGR_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_common.grinch_constants.VEHICLE_MARKER_UPDATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### grinch_common.grinch_constants.Y_CENTER_OFFSET_PERCENTAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.08

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### grinch_common.grinch_constants.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch_common.grinch_constants.MissileExplosionRaycast - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.UNIT_MGR_FLAGS - **INHERITS** -> UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- grinch_common.grinch_constants.UNIT_MGR_FLAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.BattleEventTypeInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch_common.grinch_constants.BattleEventTypeInfo - **DECLARES_METHOD** -> grinch_common.grinch_constants.BattleEventTypeInfo._make (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo - **DECLARES_PROPERTY** -> grinch_common.grinch_constants.BattleEventTypeInfo.battleEventType (Runtime property descriptor)
- grinch_common.grinch_constants.BattleEventTypeInfo - **DECLARES_METHOD** -> grinch_common.grinch_constants.BattleEventTypeInfo._replace (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo - **DECLARES_METHOD** -> grinch_common.grinch_constants.BattleEventTypeInfo._asdict (Runtime class dictionary)
- grinch_common.grinch_constants.BattleEventTypeInfo - **DECLARES_PROPERTY** -> grinch_common.grinch_constants.BattleEventTypeInfo.attackReason (Runtime property descriptor)
- grinch_common.grinch_constants.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchClientArenaComponents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> grinch_common.grinch_constants.ARENA_BONUS_TYPE_CAPS._const_type (Runtime class dictionary)
- grinch_common.grinch_constants.GrinchAbilities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- grinch_common.grinch_constants.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.packCrits (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.packDamage (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.unpackEntityDamage (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.unpackCrits (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.unpackAttackReason (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.unpackVisibility (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.unpackDamage (Runtime class dictionary)
- grinch_common.grinch_constants.BET - **DECLARES_METHOD** -> grinch_common.grinch_constants.BET.packVisibility (Runtime class dictionary)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchModeSelectorRewardID - **DECLARES_METHOD** -> grinch_common.grinch_constants.GrinchModeSelectorRewardID._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants - **IMPORTS** -> UnitBase (Runtime module namespace reference)
- grinch_common.grinch_constants.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.Configs - **DECLARES_METHOD** -> grinch_common.grinch_constants.Configs._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.StatsActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.StatsActions - **DECLARES_METHOD** -> grinch_common.grinch_constants.StatsActions._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.GrinchShells - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- grinch_common.grinch_constants.Teams - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.Teams - **DECLARES_METHOD** -> grinch_common.grinch_constants.Teams._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchVehicleClasses - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchVehicleClasses - **DECLARES_METHOD** -> grinch_common.grinch_constants.GrinchVehicleClasses._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.ConstInjector - **DECLARES_METHOD** -> grinch_common.grinch_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch_common.grinch_constants.ConstInjector - **DECLARES_METHOD** -> grinch_common.grinch_constants.ConstInjector.inject (Runtime class dictionary)
- grinch_common.grinch_constants.ConstInjector - **DECLARES_METHOD** -> grinch_common.grinch_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch_common.grinch_constants.GrinchOccupancyState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchOccupancyState - **DECLARES_METHOD** -> grinch_common.grinch_constants.GrinchOccupancyState._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.GrinchOwnershipState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.GrinchOwnershipState - **DECLARES_METHOD** -> grinch_common.grinch_constants.GrinchOwnershipState._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- grinch_common.grinch_constants.INVITATION_TYPE - **INHERITS** -> constants.INVITATION_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.INVITATION_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.CapturablePointNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_constants.EventStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_common.grinch_constants.EventStates - **DECLARES_METHOD** -> grinch_common.grinch_constants.EventStates._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.ATTACK_REASON - **INHERITS** -> constants.ATTACK_REASON (Runtime class __bases__)
- grinch_common.grinch_constants.ATTACK_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ATTACK_REASON - **DECLARES_METHOD** -> grinch_common.grinch_constants.ATTACK_REASON._const_type (Runtime class dictionary)
- grinch_common.grinch_constants.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.ROSTER_TYPE - **INHERITS** -> UnitBase.ROSTER_TYPE (Runtime class __bases__)
- grinch_common.grinch_constants.ROSTER_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants.MissileLauncherStatuses - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch_common.grinch_constants.MissileLauncherStatuses - **DECLARES_METHOD** -> grinch_common.grinch_constants.MissileLauncherStatuses._member_type_ (Runtime class dictionary)
- grinch_common.grinch_constants.GameSeasonType - **INHERITS** -> constants.GameSeasonType (Runtime class __bases__)
- grinch_common.grinch_constants.GameSeasonType - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_constants - **IMPORTS** -> arena_bonus_type_caps (Runtime module namespace reference)