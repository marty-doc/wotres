# story_mode_common.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode_common.helpers
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DISABLE_REGULAR_OPERATIONS", 
    "LONG_INT_HALF_SHIFT", 
    "MissionType", 
    "absolute_import", 
    "getRewardActionSetId", 
    "isMissionCompleted", 
    "isMissionDisabledByABGroup", 
    "isTaskCompleted", 
    "strtobool", 
    "taskBitMask", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.helpers.DISABLE_REGULAR_OPERATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

disableRegularOperations

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.helpers.LONG_INT_HALF_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.helpers.MissionType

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

### story_mode_common.helpers.MissionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.helpers.MissionType"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.helpers.getRewardActionSetId

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### story_mode_common.helpers.isMissionCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, missionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.helpers.isMissionDisabledByABGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mission, group, abConfig)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### story_mode_common.helpers.isTaskCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.helpers.strtobool

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_common.helpers.taskBitMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- story_mode_common.helpers.MissionType - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_common.helpers.MissionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_common.helpers.MissionType - **DECLARES_METHOD** -> story_mode_common.helpers.MissionType._member_type_ (Runtime class dictionary)
- story_mode_common.helpers - **IMPORTS** -> typing (Runtime module namespace reference)