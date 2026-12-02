# fun_random.gui.feature.configs.sub_modes.custom_shells

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/fun_random.gui.feature.configs.sub_modes.custom_shells
- **Objects:** 8
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.sub_modes.custom_shells

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/sub_modes/custom_shells.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FunCustomShellsSource", 
    "FunSubModeCustomShellConfigModel", 
    "FunSubModeCustomShellLayoutConfigModel", 
    "FunSubModeCustomShellSlotConfigModel", 
    "FunSubModeCustomShellsConfigModel", 
    "absolute_import", 
    "fields", 
    "funSubModeCustomShellLayoutSchema", 
    "funSubModeCustomShellSchema", 
    "funSubModeCustomShellSlotSchema", 
    "funSubModeCustomShellsSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CUSTOM", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellConfigModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellLayoutConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "shellCount", 
    "shellIndex", 
    "shellSource", 
    "slotIndex"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellSlotConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "command", 
    "imageOverride", 
    "tooltipOverride"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel.exists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource - **DECLARES_METHOD** -> fun_random.gui.feature.configs.sub_modes.custom_shells.FunCustomShellsSource._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.configs.sub_modes.custom_shells - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_shells - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellSlotConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellLayoutConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel - **DECLARES_PROPERTY** -> fun_random.gui.feature.configs.sub_modes.custom_shells.FunSubModeCustomShellsConfigModel.exists (Runtime property descriptor)
- fun_random.gui.feature.configs.sub_modes.custom_shells - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)