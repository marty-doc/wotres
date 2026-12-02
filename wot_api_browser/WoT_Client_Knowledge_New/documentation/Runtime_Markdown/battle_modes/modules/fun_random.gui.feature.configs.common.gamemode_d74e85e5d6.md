# fun_random.gui.feature.configs.common.gamemode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.configs.common.gamemode
- **Objects:** 2
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.common.gamemode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/common/gamemode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GameModeConfigurationModel", 
    "absolute_import", 
    "fields", 
    "gameModeConfigurationSchema", 
    "models", 
    "schemas"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.common.gamemode.GameModeConfigurationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "regularBoosters", 
    "regularConsumables", 
    "regularDevices", 
    "regularShells"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

## Relationships

- fun_random.gui.feature.configs.common.gamemode - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.common.gamemode.GameModeConfigurationModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.common.gamemode - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.common.gamemode - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)