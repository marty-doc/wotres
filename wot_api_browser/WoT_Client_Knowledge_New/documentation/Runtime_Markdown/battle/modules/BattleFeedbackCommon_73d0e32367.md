# BattleFeedbackCommon

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/BattleFeedbackCommon
- **Objects:** 19
- **Updated:** 2026-12-02 10:56:43

## Objects

### BattleFeedbackCommon

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/BattleFeedbackCommon.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "BATTLE_EVENTS_PROCESSING_TIMEOUT", 
    "BATTLE_EVENT_TYPE", 
    "CAPTURE_BLOCKED_POINTS_TO_REPORT", 
    "CAPTURE_BLOCKED_SESSION_TIMEOUT", 
    "CAPTURE_POINTS_TO_REPORT", 
    "NONE_SHELL_TYPE", 
    "_toSignedInt", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### BattleFeedbackCommon.ATTACK_REASON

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

**Additional Topics:** Equipment and Consumables

### BattleFeedbackCommon.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.ATTACK_REASON"
}

**Additional Topics:** Equipment and Consumables

### BattleFeedbackCommon.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.ATTACK_REASON"
}

**Additional Topics:** Equipment and Consumables

### BattleFeedbackCommon.BATTLE_EVENTS_PROCESSING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Timers and Scheduling

### BattleFeedbackCommon.BATTLE_EVENT_TYPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, Equipment and Consumables

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers

### BattleFeedbackCommon.CAPTURE_BLOCKED_POINTS_TO_REPORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### BattleFeedbackCommon.CAPTURE_BLOCKED_SESSION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### BattleFeedbackCommon.CAPTURE_POINTS_TO_REPORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### BattleFeedbackCommon.NONE_SHELL_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

127

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### BattleFeedbackCommon._toSignedInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, mask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- BattleFeedbackCommon.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- BattleFeedbackCommon.ATTACK_REASON - **DECLARES_METHOD** -> BattleFeedbackCommon.ATTACK_REASON.getIndex (Runtime class dictionary)
- BattleFeedbackCommon.ATTACK_REASON - **DECLARES_METHOD** -> BattleFeedbackCommon.ATTACK_REASON.getValue (Runtime class dictionary)