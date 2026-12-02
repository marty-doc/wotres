# fun_random.gui.feature.configs.sub_modes.sub_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.configs.sub_modes.sub_mode
- **Objects:** 10
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.sub_modes.sub_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/sub_modes/sub_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "Dict", 
    "FunSubModeCompositeConfigurationModel", 
    "FunSubModeConfigurationModel", 
    "FunSubModeCustomAbilitiesConfigModel", 
    "FunSubModeCustomShellsConfigModel", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "fields", 
    "funSubModeCompositeConfigurationSchema", 
    "funSubModeConfigurationSchema", 
    "funSubModeCustomAbilitiesSchema", 
    "funSubModeCustomShellsSchema", 
    "gameModeConfigurationSchema", 
    "models", 
    "schemas"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.sub_modes.sub_mode.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCompositeConfigurationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "common", 
    "subMode"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeConfigurationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "assetsPointer", 
    "customAbilities", 
    "customShells", 
    "hasBattleQueueWarning", 
    "isExclusiveHelpPages", 
    "pbsEfficiency", 
    "showInfoPageOnFirstVisit"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel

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

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel.exists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "exists", 
    "layouts", 
    "shells", 
    "slots"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel.exists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.sub_mode.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- fun_random.gui.feature.configs.sub_modes.sub_mode - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeConfigurationModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel - **DECLARES_PROPERTY** -> fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomAbilitiesConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.sub_mode.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.Dict - **DECLARES_METHOD** -> fun_random.gui.feature.configs.sub_modes.sub_mode.Dict._gorg (Runtime class dictionary)
- fun_random.gui.feature.configs.sub_modes.sub_mode - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCompositeConfigurationModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel - **DECLARES_PROPERTY** -> fun_random.gui.feature.configs.sub_modes.sub_mode.FunSubModeCustomShellsConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.sub_mode - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)