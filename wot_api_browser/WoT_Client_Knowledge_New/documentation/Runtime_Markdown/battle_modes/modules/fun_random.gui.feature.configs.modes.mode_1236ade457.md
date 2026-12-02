# fun_random.gui.feature.configs.modes.mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.configs.modes.mode
- **Objects:** 3
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.modes.mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/modes/mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FunModeCompositeConfigurationModel", 
    "FunModeConfigurationModel", 
    "absolute_import", 
    "fields", 
    "funModeAssetsPackConfigurationSchema", 
    "funModeCompositeConfigurationSchema", 
    "funModeConfigurationSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.modes.mode.FunModeCompositeConfigurationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "mode"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.modes.mode.FunModeConfigurationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "assetsPack"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

## Relationships

- fun_random.gui.feature.configs.modes.mode.FunModeConfigurationModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.mode - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.mode - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.mode.FunModeCompositeConfigurationModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.mode - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.mode - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)