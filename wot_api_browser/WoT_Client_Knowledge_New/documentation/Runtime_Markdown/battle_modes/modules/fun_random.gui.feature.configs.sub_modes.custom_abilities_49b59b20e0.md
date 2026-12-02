# fun_random.gui.feature.configs.sub_modes.custom_abilities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.configs.sub_modes.custom_abilities
- **Objects:** 6
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.sub_modes.custom_abilities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/sub_modes/custom_abilities.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "FunSubModeCustomAbilitiesConfigModel", 
    "FunSubModeCustomAbilityConfigModel", 
    "FunSubModeCustomAbilityLayoutConfigModel", 
    "FunSubModeCustomAbilitySlotConfigModel", 
    "absolute_import", 
    "fields", 
    "funSubModeCustomAbilitiesSchema", 
    "funSubModeCustomAbilityLayoutSchema", 
    "funSubModeCustomAbilitySchema", 
    "funSubModeCustomAbilitySlotSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "abilities", 
    "exists", 
    "layouts", 
    "slots"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel.exists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "intCD"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityLayoutConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "abilityIndex", 
    "slotIndex"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitySlotConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "command", 
    "tooltipAlias"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityLayoutConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_abilities - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilityConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel - **DECLARES_PROPERTY** -> fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitiesConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.custom_abilities - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_abilities.FunSubModeCustomAbilitySlotConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_abilities - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)