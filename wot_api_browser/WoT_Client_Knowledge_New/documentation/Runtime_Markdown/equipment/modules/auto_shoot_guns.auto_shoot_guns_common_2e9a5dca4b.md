# auto_shoot_guns.auto_shoot_guns_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/auto_shoot_guns.auto_shoot_guns_common
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:27

## Objects

### auto_shoot_guns.auto_shoot_guns_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/auto_shoot_guns/auto_shoot_guns_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ASSIST_LOG_FREQUENCY_TIMEOUT", 
    "AutoShootGunState", 
    "AutoShootPredictionState", 
    "BURST_CONFIRMATION_DELTA", 
    "BURST_CONFIRMATION_TIMEOUT", 
    "BURST_VERIFYING_DELTA", 
    "COMBAT_ACTIONS_DELAY", 
    "DISCRETE_SHOOTING_THRESHOLD", 
    "PROJECTILE_INTERVAL_SETTINGS", 
    "PROJECTILE_LOG_FREQUENCY_LIMIT", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "autoShootDynamicAttrFactors"
  ]
}

### auto_shoot_guns.auto_shoot_guns_common.ASSIST_LOG_FREQUENCY_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### auto_shoot_guns.auto_shoot_guns_common.AutoShootGunState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONTINUOUS_SHOOTING", 
    "DELAY_SHOOT", 
    "DISCRETE_SHOOTING", 
    "NAMES", 
    "NONE", 
    "NOT_SHOOT", 
    "SHOOTING_STATES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### auto_shoot_guns.auto_shoot_guns_common.AutoShootPredictionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVATED", 
    "ACTIVATION", 
    "ACTIVE", 
    "CONFIRMABLE", 
    "COOLDOWN", 
    "COOLDOWNABLE", 
    "DEACTIVATION", 
    "DISABLEABLE", 
    "NAMES", 
    "NOT_ACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### auto_shoot_guns.auto_shoot_guns_common.BURST_CONFIRMATION_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.BURST_CONFIRMATION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### auto_shoot_guns.auto_shoot_guns_common.BURST_VERIFYING_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.COMBAT_ACTIONS_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Timers and Scheduling

### auto_shoot_guns.auto_shoot_guns_common.DISCRETE_SHOOTING_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### auto_shoot_guns.auto_shoot_guns_common.PROJECTILE_INTERVAL_SETTINGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_PROJECTILE_INTERVAL", 
    "PROJECTILE_INTERVAL_LIMITS"
  ], 
  "bases": []
}

**Additional Topics:** Ballistics and Shells, Resources and Configuration, XML and Game Configuration

### auto_shoot_guns.auto_shoot_guns_common.PROJECTILE_LOG_FREQUENCY_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells

### auto_shoot_guns.auto_shoot_guns_common.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling

### auto_shoot_guns.auto_shoot_guns_common.autoShootDynamicAttrFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- auto_shoot_guns.auto_shoot_guns_common.AutoShootGunState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- auto_shoot_guns.auto_shoot_guns_common.AutoShootPredictionState - **INHERITS** -> __builtin__.object (Runtime class __bases__)