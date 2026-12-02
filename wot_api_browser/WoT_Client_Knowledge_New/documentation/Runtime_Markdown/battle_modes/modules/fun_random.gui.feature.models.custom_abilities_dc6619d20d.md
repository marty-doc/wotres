# fun_random.gui.feature.models.custom_abilities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.models.custom_abilities
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:24

## Objects

### fun_random.gui.feature.models.custom_abilities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/models/custom_abilities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "FunCustomAbility", 
    "FunCustomAbilitySlot", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_abilities.FunCustomAbility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromCustomEquipmentConfig", 
    "fromEquipmentItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromCustomEquipmentConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, abilityConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbility"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromEquipmentItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbility"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ability", 
    "command", 
    "fromCustomLayoutConfig", 
    "tooltipAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.ability

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.command

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.fromCustomLayoutConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, customAbilitiesConfig, layoutConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.tooltipAlias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.feature.models.custom_abilities.FunCustomAbility - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbility - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromCustomEquipmentConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbility - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromEquipmentItem (Runtime class dictionary)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.command (Runtime property descriptor)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.ability (Runtime property descriptor)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot - **DECLARES_METHOD** -> fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.fromCustomLayoutConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot - **DECLARES_PROPERTY** -> fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.tooltipAlias (Runtime property descriptor)
- fun_random.gui.feature.models.custom_abilities - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.models.custom_abilities - **IMPORTS** -> items.vehicles (Runtime module namespace reference)