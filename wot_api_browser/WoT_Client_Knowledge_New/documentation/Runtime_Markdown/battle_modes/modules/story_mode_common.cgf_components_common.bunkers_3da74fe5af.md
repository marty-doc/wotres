# story_mode_common.cgf_components_common.bunkers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode_common.cgf_components_common.bunkers
- **Objects:** 16
- **Updated:** 2026-12-02 11:23:04

## Objects

### story_mode_common.cgf_components_common.bunkers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/common/story_mode_common/cgf_components_common/bunkers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BunkerLogicComponentDescriptor", 
    "CGF", 
    "ComponentProperty", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ATTACK_REASON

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, attackReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ATTACK_REASON"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "destroyedChild", 
    "destructibleEntityId", 
    "domain", 
    "editorTitle", 
    "markerDistance", 
    "resistAttackReasons", 
    "transitionChild"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.destroyedChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.destructibleEntityId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.markerDistance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.resistAttackReasons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.transitionChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### story_mode_common.cgf_components_common.bunkers.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode_common.cgf_components_common.bunkers.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode_common.cgf_components_common.bunkers.ComponentProperty"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- story_mode_common.cgf_components_common.bunkers.ATTACK_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.cgf_components_common.bunkers.ATTACK_REASON - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getIndex (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.ATTACK_REASON - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.ATTACK_REASON.getValue (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty - **DECLARES_PROPERTY** -> story_mode_common.cgf_components_common.bunkers.ComponentProperty.index (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty - **DECLARES_PROPERTY** -> story_mode_common.cgf_components_common.bunkers.ComponentProperty.name (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.ComponentProperty.applyIndex (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty - **DECLARES_PROPERTY** -> story_mode_common.cgf_components_common.bunkers.ComponentProperty.ownerName (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.ComponentProperty - **DECLARES_PROPERTY** -> story_mode_common.cgf_components_common.bunkers.ComponentProperty.metadata (Runtime property descriptor)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.markerDistance (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.resistAttackReasons (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.transitionChild (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.destructibleEntityId (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor - **DECLARES_METHOD** -> story_mode_common.cgf_components_common.bunkers.BunkerLogicComponentDescriptor.destroyedChild (Runtime class dictionary)
- story_mode_common.cgf_components_common.bunkers - **IMPORTS** -> CGF (Runtime module namespace reference)