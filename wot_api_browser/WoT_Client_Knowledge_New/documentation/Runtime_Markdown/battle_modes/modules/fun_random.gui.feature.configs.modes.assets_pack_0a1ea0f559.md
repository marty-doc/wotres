# fun_random.gui.feature.configs.modes.assets_pack

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.configs.modes.assets_pack
- **Objects:** 7
- **Updated:** 2026-12-02 10:59:23

## Objects

### fun_random.gui.feature.configs.modes.assets_pack

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/configs/modes/assets_pack.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "FunHangarEventBannerConfigModel", 
    "FunModeAssetsPackConfigurationModel", 
    "FunProgressionViewConfigModel", 
    "R", 
    "absolute_import", 
    "fields", 
    "funHangarEventBannerConfigurationSchema", 
    "funModeAssetsPackConfigurationSchema", 
    "funProgressionViewConfigurationSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.configs.modes.assets_pack.FunHangarEventBannerConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "borderColor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "assetsPointer", 
    "getIconsResRoot", 
    "getLocalsResRoot", 
    "hangarEventBanner", 
    "progressionView"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.configs.modes.assets_pack.FunProgressionViewConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "pointsTitleFontColors", 
    "pointsValueFontColor", 
    "rewardCounterFontColor", 
    "stagesFontColors"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Resources and Configuration

### fun_random.gui.feature.configs.modes.assets_pack.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel - **DECLARES_METHOD** -> fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel - **DECLARES_METHOD** -> fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.configs.modes.assets_pack - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.assets_pack - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.assets_pack.FunProgressionViewConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.assets_pack - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.assets_pack.FunHangarEventBannerConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.assets_pack - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)