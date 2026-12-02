# personal_missions_config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/personal_missions_config
- **Objects:** 20
- **Updated:** 2026-12-02 11:22:27

## Objects

### personal_missions_config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/personal_missions_config.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ASSIST_TYPES", 
    "ATTACK_REASON", 
    "CONDITION_ICON", 
    "CRIT_TYPES", 
    "DESCRIPTIONS", 
    "DISPLAY_TYPE", 
    "MULTIPLIER_TYPE", 
    "PM2_VERSION", 
    "PROCESSOR_PARAMETERS", 
    "PROGRESS_TEMPLATE", 
    "TARGET_NATIONS", 
    "VEHICLE_CLASS", 
    "VISIBLE_SCOPE", 
    "_config", 
    "absolute_import", 
    "getQuestConfig"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.ASSIST_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "INSPIRE", 
    "RADIO", 
    "SMOKE", 
    "STUN", 
    "TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_config.ATTACK_REASON"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_config.ATTACK_REASON"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.CONDITION_ICON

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.CRIT_TYPES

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.DESCRIPTIONS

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.DESCRIPTIONS.AVERAGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_config.DESCRIPTIONS"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.DESCRIPTIONS.HEADER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_config.DESCRIPTIONS"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.DESCRIPTIONS.REGULAR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "personal_missions_config.DESCRIPTIONS"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.DISPLAY_TYPE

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.MULTIPLIER_TYPE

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.PM2_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-85791037

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.PROCESSOR_PARAMETERS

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

**Additional Topics:** Missions and Objectives, Platform and System Integration, Resources and Configuration

### personal_missions_config.PROGRESS_TEMPLATE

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.TARGET_NATIONS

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.VEHICLE_CLASS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": []
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Vehicles

### personal_missions_config.VISIBLE_SCOPE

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

**Additional Topics:** Missions and Objectives, Resources and Configuration

### personal_missions_config.getQuestConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

## Relationships

- personal_missions_config.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions_config.ATTACK_REASON - **DECLARES_METHOD** -> personal_missions_config.ATTACK_REASON.getIndex (Runtime class dictionary)
- personal_missions_config.ATTACK_REASON - **DECLARES_METHOD** -> personal_missions_config.ATTACK_REASON.getValue (Runtime class dictionary)
- personal_missions_config.CRIT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions_config.ASSIST_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions_config.DESCRIPTIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- personal_missions_config.DESCRIPTIONS - **DECLARES_METHOD** -> personal_missions_config.DESCRIPTIONS.HEADER (Runtime class dictionary)
- personal_missions_config.DESCRIPTIONS - **DECLARES_METHOD** -> personal_missions_config.DESCRIPTIONS.REGULAR (Runtime class dictionary)
- personal_missions_config.DESCRIPTIONS - **DECLARES_METHOD** -> personal_missions_config.DESCRIPTIONS.AVERAGE (Runtime class dictionary)