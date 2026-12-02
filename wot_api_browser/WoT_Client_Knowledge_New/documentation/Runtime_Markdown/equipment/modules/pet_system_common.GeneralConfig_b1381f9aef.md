# pet_system_common.GeneralConfig

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/pet_system_common.GeneralConfig
- **Objects:** 9
- **Updated:** 2026-12-02 11:22:27

## Objects

### pet_system_common.GeneralConfig

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/pet_system_common/GeneralConfig.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "GeneralConfig", 
    "absolute_import", 
    "pc", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "bonusesPerDay", 
    "eventsMaxBattles", 
    "eventsMinBattles", 
    "eventsPerDay", 
    "isEnabled", 
    "showCaseEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig.bonusesPerDay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig.eventsMaxBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

**Additional Topics:** Battle Logic, Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig.eventsMinBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

**Additional Topics:** Battle Logic, Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig.eventsPerDay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.GeneralConfig.showCaseEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "pet_system_common.GeneralConfig.GeneralConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### pet_system_common.GeneralConfig.pc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BONUSES_PER_DAY", 
    "CONFIG_NAME", 
    "ENABLED", 
    "EVENT_MAX_BATTLES", 
    "EVENT_MIN_BATTLES", 
    "EVENT_PER_DAY", 
    "SHOW_CASE_ENABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

## Relationships

- pet_system_common.GeneralConfig.pc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.GeneralConfig - **IMPORTS** -> typing (Runtime module namespace reference)
- pet_system_common.GeneralConfig.GeneralConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- pet_system_common.GeneralConfig.GeneralConfig - **DECLARES_PROPERTY** -> pet_system_common.GeneralConfig.GeneralConfig.eventsMaxBattles (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig - **DECLARES_PROPERTY** -> pet_system_common.GeneralConfig.GeneralConfig.eventsMinBattles (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig - **DECLARES_PROPERTY** -> pet_system_common.GeneralConfig.GeneralConfig.showCaseEnabled (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig - **DECLARES_PROPERTY** -> pet_system_common.GeneralConfig.GeneralConfig.eventsPerDay (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig - **DECLARES_PROPERTY** -> pet_system_common.GeneralConfig.GeneralConfig.bonusesPerDay (Runtime property descriptor)
- pet_system_common.GeneralConfig.GeneralConfig - **DECLARES_PROPERTY** -> pet_system_common.GeneralConfig.GeneralConfig.isEnabled (Runtime property descriptor)