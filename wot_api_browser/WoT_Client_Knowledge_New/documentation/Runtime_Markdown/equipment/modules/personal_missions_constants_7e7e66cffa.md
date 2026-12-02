# personal_missions_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/personal_missions_constants
- **Objects:** 26
- **Updated:** 2026-12-02 11:22:27

## Objects

### personal_missions_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/personal_missions_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AverageDescription", 
    "CONDITION_ICON", 
    "CONFIG_KEYS", 
    "CONTAINER", 
    "CRIT_TYPES", 
    "DESCRIPTIONS", 
    "DISPLAY_TYPE", 
    "HeaderDescription", 
    "IClientDescription", 
    "MISSION_TYPES", 
    "MULTIPLIER_SCOPE", 
    "MULTIPLIER_TYPE", 
    "PROCESSOR_PARAMETERS", 
    "PROGRESS_TEMPLATE", 
    "RegularDescription", 
    "TARGET_NATIONS", 
    "VEHICLE_RESTRICTION_MAX_LEVEL", 
    "VEHICLE_RESTRICTION_MIN_LEVEL", 
    "VISIBLE_SCOPE"
  ]
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.AverageDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "counterID", 
    "iconID", 
    "isInOrGroup", 
    "limiterID", 
    "priority"
  ], 
  "bases": [
    "personal_missions_constants.RegularDescription"
  ]
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.CONDITION_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.CONFIG_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLES_UNIQUE_VEHICLES", 
    "GOAL", 
    "IS_AWARD", 
    "IS_MAIN", 
    "PARAMS", 
    "UNIQUE_BATTLES_COUNT", 
    "UNIQUE_VEHICLE", 
    "VISIBLE_SCOPE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_constants.CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.CRIT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_MODULES", 
    "DESTROYED_INNER_MODULES_AND_TANKMAN", 
    "DESTROYED_TRACKS", 
    "INNER_MODULES_AND_TANKMEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.DESCRIPTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AVERAGE", 
    "HEADER", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.DESCRIPTIONS.AVERAGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_constants.DESCRIPTIONS"
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.DESCRIPTIONS.HEADER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_constants.DESCRIPTIONS"
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.DESCRIPTIONS.REGULAR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_constants.DESCRIPTIONS"
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.DISPLAY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.HeaderDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "displayType", 
    "getContainerType", 
    "isInOrGroup"
  ], 
  "bases": [
    "personal_missions_constants.IClientDescription"
  ]
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.HeaderDescription.getContainerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_constants.HeaderDescription"
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.IClientDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getContainerType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### personal_missions_constants.IClientDescription.getContainerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_constants.IClientDescription"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### personal_missions_constants.MISSION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSIST", 
    "AUTO", 
    "DAMAGE", 
    "KILL", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.MULTIPLIER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CARD", 
    "POST_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.MULTIPLIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ATTEMPTS", 
    "PROGRESS"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.PROCESSOR_PARAMETERS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ASSIST_TYPES", 
    "ATTACKER_CLASSES", 
    "ATTACKER_DEALT_MORE_DAMAGE", 
    "ATTACKER_MOVING_SPEED_GREATER_OR_EQUAL", 
    "ATTACKER_STAY_ALIVE", 
    "ATTACKER_UNHARMED", 
    "ATTACKER_WAS_INVISIBLE", 
    "ATTACK_REASONS", 
    "CRIT_TYPES", 
    "DAMAGE_DEALT", 
    "DESIRED_POSITION", 
    "DIRECT_HITS_RECEIVED", 
    "DISTANCE_GREATER_OR_EQUAL", 
    "DISTANCE_IN_VISION_RADIUS", 
    "DISTANCE_SHORTER_OR_EQUAL", 
    "HITS", 
    "MARK_OF_MASTERY", 
    "MEDAL", 
    "SHOULD_BE_INVISIBLE", 
    "SHOULD_BE_UNSPOTTED", 
    "STUN_SEVERAL_TARGETS", 
    "TARGET_ALLIANCE", 
    "TARGET_CLASSES", 
    "TARGET_IMMOBILIZED", 
    "TARGET_IS_MOVING", 
    "TARGET_IS_NOT_SPOTTED", 
    "TARGET_IS_STATIONARY", 
    "TARGET_LEVEL_DIFF", 
    "TARGET_LEVEL_GREATER_OR_EQUAL", 
    "TARGET_NATIONS", 
    "UNIQUE_ATTACKER", 
    "UNIQUE_TARGET", 
    "VEHICLE_HEALTH_FACTOR"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### personal_missions_constants.PROGRESS_TEMPLATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIATHLON", 
    "BINARY", 
    "COUNTER", 
    "VALUE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.RegularDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getContainerType", 
    "iconID", 
    "isInOrGroup", 
    "limiterID", 
    "priority"
  ], 
  "bases": [
    "personal_missions_constants.IClientDescription"
  ]
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.RegularDescription.getContainerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_constants.RegularDescription"
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.TARGET_NATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANOTHER_ALLIANCE", 
    "SAME_ALLIANCE"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

### personal_missions_constants.VEHICLE_RESTRICTION_MAX_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Vehicles

### personal_missions_constants.VEHICLE_RESTRICTION_MIN_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Vehicles

### personal_missions_constants.VISIBLE_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "HANGAR"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives

## Relationships

- personal_missions_constants.RegularDescription - **INHERITS** -> personal_missions_constants.IClientDescription (Runtime class __bases__)
- personal_missions_constants.RegularDescription - **DECLARES_METHOD** -> personal_missions_constants.RegularDescription.getContainerType (Runtime class dictionary)
- personal_missions_constants.IClientDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions_constants.IClientDescription - **DECLARES_METHOD** -> personal_missions_constants.IClientDescription.getContainerType (Runtime class dictionary)
- personal_missions_constants.HeaderDescription - **INHERITS** -> personal_missions_constants.IClientDescription (Runtime class __bases__)
- personal_missions_constants.HeaderDescription - **DECLARES_METHOD** -> personal_missions_constants.HeaderDescription.getContainerType (Runtime class dictionary)
- personal_missions_constants.AverageDescription - **INHERITS** -> personal_missions_constants.RegularDescription (Runtime class __bases__)
- personal_missions_constants.DESCRIPTIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions_constants.DESCRIPTIONS - **DECLARES_METHOD** -> personal_missions_constants.DESCRIPTIONS.HEADER (Runtime class dictionary)
- personal_missions_constants.DESCRIPTIONS - **DECLARES_METHOD** -> personal_missions_constants.DESCRIPTIONS.REGULAR (Runtime class dictionary)
- personal_missions_constants.DESCRIPTIONS - **DECLARES_METHOD** -> personal_missions_constants.DESCRIPTIONS.AVERAGE (Runtime class dictionary)
- personal_missions_constants.CRIT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)