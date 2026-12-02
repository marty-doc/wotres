# story_mode_common.configs.story_mode_missions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode_common.configs.story_mode_missions
- **Objects:** 73
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.configs.story_mode_missions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/configs/story_mode_missions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "AutoCompleteTaskModel", 
    "BattlesCountLockModel", 
    "ConditionModel", 
    "EVENT_MISSION_MIN_ID", 
    "GameParamsSchema", 
    "GameParamsScopeFlags", 
    "LockByMissionModel", 
    "MissionDisabledTimerModel", 
    "MissionId", 
    "MissionLockCondition", 
    "MissionLockerModel", 
    "MissionModel", 
    "MissionTaskModel", 
    "MissionType", 
    "MissionsDifficulty", 
    "MissionsModel", 
    "OnboardingModel", 
    "STORY_MODE_BONUS_TYPES", 
    "SoundSchema", 
    "SoundsModel", 
    "TaskConditionSchema", 
    "TaskConditionType", 
    "TaskId", 
    "ValidateAutoCompleteTasks", 
    "ValidateLockingMission", 
    "ValidateMissionIds", 
    "VehicleModel", 
    "_RewardField", 
    "_autoCompleteTaskSchema", 
    "_getRewardReaders", 
    "_logger", 
    "_missionDisabledTimerSchema", 
    "_missionTaskSchema", 
    "_soundsSchema", 
    "_validateMissionDisabledTimer", 
    "_validateMissionLockers", 
    "_validateShowRewardHasReward", 
    "absolute_import", 
    "battlesCountLockSchema", 
    "datetime", 
    "exceptions", 
    "fields", 
    "isMissionCompleted", 
    "lockByMissionSchema", 
    "logging", 
    "missionLockerSchema", 
    "missionSchema", 
    "missionSoundSchema", 
    "missionsSchema", 
    "models", 
    "onboardingSchema", 
    "schemas", 
    "typing", 
    "validate", 
    "validateBonusType", 
    "vehicleSchema", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.AutoCompleteTaskModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "giveReward", 
    "missionId", 
    "taskId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.BattlesCountLockModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "battlesCount", 
    "getLockReason"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.BattlesCountLockModel.getLockReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.BattlesCountLockModel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.ConditionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "name", 
    "type", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.EVENT_MISSION_MIN_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.GameParamsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.GameParamsSchema.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.GameParamsSchema.gpKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.GameParamsSchema"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.GameParamsScopeFlags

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.GameParamsScopeFlags._member_type_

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
  "owner_class": "story_mode_common.configs.story_mode_missions.GameParamsScopeFlags"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.LockByMissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getLockReason", 
    "missionId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.LockByMissionModel.getLockReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.LockByMissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionDisabledTimerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "endAt", 
    "showAt"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Timers and Scheduling

### story_mode_common.configs.story_mode_missions.MissionId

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionId._member_type_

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
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionId"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionLockCondition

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionLockCondition._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionLockCondition"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionLockerModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "active", 
    "battlesCount", 
    "byMission", 
    "getLockReason"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionLockerModel.getLockReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, battlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionLockerModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "bonusType", 
    "difficulty", 
    "disabledTimer", 
    "displayName", 
    "enabled", 
    "geometry", 
    "getBattlesToUnlock", 
    "getLockReason", 
    "getMissionReward", 
    "getSwitchVehicles", 
    "getTask", 
    "getTaskConditionValues", 
    "getTasksReward", 
    "getUnlockedTasks", 
    "hasOutroVideo", 
    "isEvent", 
    "missionId", 
    "missionLocker", 
    "missionType", 
    "newbieBattlesMax", 
    "newbieBattlesMin", 
    "reward", 
    "showRewardInBattleResults", 
    "sounds", 
    "spawnGroup", 
    "switchVehicles", 
    "tasks", 
    "unlockMission", 
    "vehicle"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getBattlesToUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getLockReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress, battlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getMissionReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getSwitchVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### story_mode_common.configs.story_mode_missions.MissionModel.getTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getTaskConditionValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getTasksReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.getUnlockedTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionModel.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionTaskModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "autoCompleteTasks", 
    "conditions", 
    "getCondition", 
    "id", 
    "isLocked", 
    "reward", 
    "unlockDate"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionTaskModel.getCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionTaskModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionTaskModel.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionTaskModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionType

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsDifficulty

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsDifficulty._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsDifficulty"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_eventMissions", 
    "_lastMissionId", 
    "_missionsById", 
    "_regularMissions", 
    "filter", 
    "getMission", 
    "isEvent", 
    "isEventEnabled", 
    "isOnboarding", 
    "missions", 
    "onboarding", 
    "onboardingLastMissionId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel.filter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel.getMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel.isEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel.isEventEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel.isOnboarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.MissionsModel.onboardingLastMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.OnboardingModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "reward"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.SoundSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.SoundsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ambience", 
    "battleMusic", 
    "music"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_deserialize", 
    "serialize"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionSchema._deserialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionSchema"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionSchema.serialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionSchema"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FLOAT", 
    "INT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getSchemaFieldType", 
    "getVseSlotType"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionType.getSchemaFieldType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskConditionType.getVseSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskId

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.TaskId._member_type_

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
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskId"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate.IterableValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks.createStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions.ValidateLockingMission

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate.IterableValidator"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions.ValidateLockingMission.createStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.ValidateLockingMission"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions.ValidateMissionIds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "dict2model.validate.IterableOfSequential"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions.VehicleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "equipments", 
    "getEquipmentsSetup", 
    "name", 
    "styleId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### story_mode_common.configs.story_mode_missions.VehicleModel.getEquipmentsSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions.VehicleModel"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Vehicles

### story_mode_common.configs.story_mode_missions._RewardField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### story_mode_common.configs.story_mode_missions._RewardField._deserialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incoming, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.configs.story_mode_missions._RewardField"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### story_mode_common.configs.story_mode_missions._getRewardReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### story_mode_common.configs.story_mode_missions._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions._validateMissionDisabledTimer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions._validateMissionLockers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (lockerModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

### story_mode_common.configs.story_mode_missions._validateShowRewardHasReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### story_mode_common.configs.story_mode_missions.isMissionCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, missionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.missionSoundSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode_common.configs.sounds_schema.SoundSchema"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode_common.configs.story_mode_missions.validateBonusType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, Security and Validation

## Relationships

- story_mode_common.configs.story_mode_missions.TaskConditionSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskConditionSchema - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.TaskConditionSchema._deserialize (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionSchema - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.TaskConditionSchema.serialize (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionType - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionType._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.SoundSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsModel - **DECLARES_PROPERTY** -> story_mode_common.configs.story_mode_missions.MissionsModel.isEventEnabled (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.MissionsModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionsModel.isEvent (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionsModel.filter (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel - **DECLARES_PROPERTY** -> story_mode_common.configs.story_mode_missions.MissionsModel.onboardingLastMissionId (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.MissionsModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionsModel.getMission (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionsModel.isOnboarding (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.GameParamsScopeFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.GameParamsScopeFlags - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.GameParamsScopeFlags._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionLockCondition - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockCondition - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockCondition - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionLockCondition._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.OnboardingModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ValidateMissionIds - **INHERITS** -> dict2model.validate.IterableOfSequential (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions.MissionsDifficulty - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsDifficulty - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsDifficulty - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionsDifficulty._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.ConditionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.BattlesCountLockModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.BattlesCountLockModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.BattlesCountLockModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionDisabledTimerModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockerModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockerModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionLockerModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskConditionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskConditionType - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.TaskConditionType._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionType - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.TaskConditionType.getVseSlotType (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionType - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.TaskConditionType.getSchemaFieldType (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.SoundsModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions.VehicleModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.VehicleModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.VehicleModel.getEquipmentsSetup (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getBattlesToUnlock (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getTasksReward (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getMissionReward (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_PROPERTY** -> story_mode_common.configs.story_mode_missions.MissionModel.isEvent (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getUnlockedTasks (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getSwitchVehicles (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getTask (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionModel.getTaskConditionValues (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionId - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionId._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions._RewardField - **INHERITS** -> dict2model.fields.Field (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions._RewardField - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions._RewardField._deserialize (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks - **INHERITS** -> dict2model.validate.IterableValidator (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks.createStorage (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions - **EXPOSES_RUNTIME_INSTANCE** -> story_mode_common.configs.sounds_schema.SoundSchema (Instance found in module global namespace)
- story_mode_common.configs.story_mode_missions.AutoCompleteTaskModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> datetime (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> logging (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions.LockByMissionModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.LockByMissionModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.LockByMissionModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions.MissionTaskModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionTaskModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionTaskModel.isLocked (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionTaskModel - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.MissionTaskModel.getCondition (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.ValidateLockingMission - **INHERITS** -> dict2model.validate.IterableValidator (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ValidateLockingMission - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.ValidateLockingMission.createStorage (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskId - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.TaskId._member_type_ (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions - **IMPORTS** -> dict2model.exceptions (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions.GameParamsSchema - **INHERITS** -> dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.GameParamsSchema - **DECLARES_METHOD** -> story_mode_common.configs.story_mode_missions.GameParamsSchema.getModel (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.GameParamsSchema - **DECLARES_PROPERTY** -> story_mode_common.configs.story_mode_missions.GameParamsSchema.gpKey (Runtime property descriptor)