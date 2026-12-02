# items.components.skills_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/items.components.skills_components
- **Objects:** 44
- **Updated:** 2026-12-02 11:20:10

## Objects

### items.components.skills_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/skills_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BasicSkill", 
    "BrotherhoodSkill", 
    "CommanderEnemyShotPredictor", 
    "CommanderSkillWithDelay", 
    "CommanderTutorSkill", 
    "CommonSkill", 
    "CrewMasterySkill", 
    "DriverSmoothDrivingSkill", 
    "ExtendedSkill", 
    "GunnerArmorerSkill", 
    "GunnerSniperSkill", 
    "Optional", 
    "RadiomanLastEffortSkill", 
    "SkillTypeName", 
    "SkillsConfig", 
    "StubPerkIDs", 
    "absolute_import", 
    "legacy_stuff", 
    "skills_constants"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_BasicSkill__name", 
    "_BasicSkill__uiSettings", 
    "_BasicSkill__vsePerk", 
    "kpi", 
    "name", 
    "params", 
    "recreate", 
    "situational", 
    "tooltipSection", 
    "typeName", 
    "uiSettings", 
    "vsePerk"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.params

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.recreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.tooltipSection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.skills_components.BasicSkill.typeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BasicSkill.uiSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.skills_components.BasicSkill.vsePerk

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BasicSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BrotherhoodSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "crewLevelIncrease"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.BrotherhoodSkill.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.BrotherhoodSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderEnemyShotPredictor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "explosionMultiplier", 
    "minExplosionRadius", 
    "recalculatingHeight", 
    "targetRadius"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderEnemyShotPredictor.explosionMultiplier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderEnemyShotPredictor.minExplosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderEnemyShotPredictor.recalculatingHeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderEnemyShotPredictor.targetRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderEnemyShotPredictor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderSkillWithDelay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "delay"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.skills_components.CommanderSkillWithDelay.delay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderSkillWithDelay"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### items.components.skills_components.CommanderTutorSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "efficiency", 
    "xpBonusFactorPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderTutorSkill.efficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderTutorSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommanderTutorSkill.xpBonusFactorPerLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CommanderTutorSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CommonSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CrewMasterySkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "crewLevelIncrease"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.CrewMasterySkill.crewLevelIncrease

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.CrewMasterySkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.DriverSmoothDrivingSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "shotDispersionFactorPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.DriverSmoothDrivingSkill.shotDispersionFactorPerLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.DriverSmoothDrivingSkill"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.ExtendedSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_setOfParameters", 
    "recreate"
  ], 
  "bases": [
    "items.components.skills_components.BasicSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.ExtendedSkill.recreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.skills_components.ExtendedSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.GunnerArmorerSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "shotDispersionFactorPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.GunnerArmorerSkill.shotDispersionFactorPerLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.GunnerArmorerSkill"
}

**Additional Topics:** Aiming and Accuracy, Armor and Protection, Entities and Components, Equipment and Consumables

### items.components.skills_components.GunnerSniperSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "deviceChanceToHitBoost"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.GunnerSniperSkill.deviceChanceToHitBoost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.GunnerSniperSkill"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, User Interface

### items.components.skills_components.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.RadiomanLastEffortSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "chanceToHitPerLevel", 
    "durationPerLevel"
  ], 
  "bases": [
    "items.components.skills_components.ExtendedSkill"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.RadiomanLastEffortSkill.chanceToHitPerLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.RadiomanLastEffortSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.RadiomanLastEffortSkill.durationPerLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.skills_components.RadiomanLastEffortSkill"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.SkillTypeName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMANDER_SPECIAL", 
    "COMMON", 
    "MAIN", 
    "SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.skills_components.SkillsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "addSkill", 
    "brotherhood", 
    "camouflage", 
    "commander", 
    "commander_coordination", 
    "commander_eagleEye", 
    "commander_emergency", 
    "commander_enemyShotPredictor", 
    "commander_holdLine", 
    "commander_practical", 
    "commander_sixthSense", 
    "commander_staySharp", 
    "commander_tutor", 
    "driver", 
    "driver_badRoadsKing", 
    "driver_bulletproof", 
    "driver_motorExpert", 
    "driver_rammingMaster", 
    "driver_reliablePlacement", 
    "driver_smoothDriving", 
    "driver_suspensionRepair", 
    "driver_virtuoso", 
    "fireFighting", 
    "getNumberOfActiveSkills", 
    "getSkill", 
    "gunner", 
    "gunner_armorer", 
    "gunner_focus", 
    "gunner_loneWolf", 
    "gunner_pointBlast", 
    "gunner_quickAiming", 
    "gunner_rancorous", 
    "gunner_smoothTurret", 
    "gunner_sniper", 
    "loader", 
    "loader_ammunitionImprove", 
    "loader_desperado", 
    "loader_intuition", 
    "loader_magMastery", 
    "loader_melee", 
    "loader_pedant", 
    "loader_perfectCharge", 
    "loader_secondChance", 
    "radioman", 
    "radioman_battleTempered", 
    "radioman_expert", 
    "radioman_finder", 
    "radioman_interference", 
    "radioman_sideBySide", 
    "radioman_signalInterception", 
    "radioman_threatSearch", 
    "repair", 
    "vsePerkToSkill"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.skills_components.SkillsConfig.addSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, skill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.skills_components.SkillsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.skills_components.SkillsConfig.getNumberOfActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.skills_components.SkillsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.skills_components.SkillsConfig.getSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.skills_components.SkillsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.skills_components.StubPerkIDs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMMANDER_TUTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- items.components.skills_components.DriverSmoothDrivingSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.DriverSmoothDrivingSkill - **DECLARES_PROPERTY** -> items.components.skills_components.DriverSmoothDrivingSkill.shotDispersionFactorPerLevel (Runtime property descriptor)
- items.components.skills_components.SkillsConfig - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.skills_components.SkillsConfig - **DECLARES_METHOD** -> items.components.skills_components.SkillsConfig.getSkill (Runtime class dictionary)
- items.components.skills_components.SkillsConfig - **DECLARES_METHOD** -> items.components.skills_components.SkillsConfig.addSkill (Runtime class dictionary)
- items.components.skills_components.SkillsConfig - **DECLARES_METHOD** -> items.components.skills_components.SkillsConfig.getNumberOfActiveSkills (Runtime class dictionary)
- items.components.skills_components.ExtendedSkill - **INHERITS** -> items.components.skills_components.BasicSkill (Runtime class __bases__)
- items.components.skills_components.ExtendedSkill - **DECLARES_METHOD** -> items.components.skills_components.ExtendedSkill.recreate (Runtime class dictionary)
- items.components.skills_components.CommanderEnemyShotPredictor - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderEnemyShotPredictor - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderEnemyShotPredictor.targetRadius (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderEnemyShotPredictor.explosionMultiplier (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderEnemyShotPredictor.minExplosionRadius (Runtime property descriptor)
- items.components.skills_components.CommanderEnemyShotPredictor - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderEnemyShotPredictor.recalculatingHeight (Runtime property descriptor)
- items.components.skills_components.RadiomanLastEffortSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.RadiomanLastEffortSkill - **DECLARES_PROPERTY** -> items.components.skills_components.RadiomanLastEffortSkill.chanceToHitPerLevel (Runtime property descriptor)
- items.components.skills_components.RadiomanLastEffortSkill - **DECLARES_PROPERTY** -> items.components.skills_components.RadiomanLastEffortSkill.durationPerLevel (Runtime property descriptor)
- items.components.skills_components.CrewMasterySkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CrewMasterySkill - **DECLARES_PROPERTY** -> items.components.skills_components.CrewMasterySkill.crewLevelIncrease (Runtime property descriptor)
- items.components.skills_components.StubPerkIDs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.skills_components.BasicSkill - **INHERITS** -> items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.name (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.uiSettings (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_METHOD** -> items.components.skills_components.BasicSkill.recreate (Runtime class dictionary)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.vsePerk (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.typeName (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.situational (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.kpi (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.params (Runtime property descriptor)
- items.components.skills_components.BasicSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BasicSkill.tooltipSection (Runtime property descriptor)
- items.components.skills_components.GunnerArmorerSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.GunnerArmorerSkill - **DECLARES_PROPERTY** -> items.components.skills_components.GunnerArmorerSkill.shotDispersionFactorPerLevel (Runtime property descriptor)
- items.components.skills_components.CommonSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderTutorSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderTutorSkill - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderTutorSkill.efficiency (Runtime property descriptor)
- items.components.skills_components.CommanderTutorSkill - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderTutorSkill.xpBonusFactorPerLevel (Runtime property descriptor)
- items.components.skills_components.BrotherhoodSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.BrotherhoodSkill - **DECLARES_PROPERTY** -> items.components.skills_components.BrotherhoodSkill.crewLevelIncrease (Runtime property descriptor)
- items.components.skills_components.CommanderSkillWithDelay - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.CommanderSkillWithDelay - **DECLARES_PROPERTY** -> items.components.skills_components.CommanderSkillWithDelay.delay (Runtime property descriptor)
- items.components.skills_components - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- items.components.skills_components - **IMPORTS** -> items.components.legacy_stuff (Runtime module namespace reference)
- items.components.skills_components.GunnerSniperSkill - **INHERITS** -> items.components.skills_components.ExtendedSkill (Runtime class __bases__)
- items.components.skills_components.GunnerSniperSkill - **DECLARES_PROPERTY** -> items.components.skills_components.GunnerSniperSkill.deviceChanceToHitBoost (Runtime property descriptor)
- items.components.skills_components.SkillTypeName - **INHERITS** -> __builtin__.object (Runtime class __bases__)