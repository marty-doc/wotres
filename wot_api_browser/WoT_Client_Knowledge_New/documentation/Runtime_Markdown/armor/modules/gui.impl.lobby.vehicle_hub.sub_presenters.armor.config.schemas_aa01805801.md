# gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas
- **Objects:** 11
- **Updated:** 2026-12-02 11:14:06

## Objects

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/schemas.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ArmorScaleModel", 
    "ColorListModel", 
    "ConfigModel", 
    "TIER_MAX_VALUE", 
    "TIER_MIN_VALUE", 
    "TierListModel", 
    "TierModel", 
    "absolute_import", 
    "armorScaleSchema", 
    "colorListSchema", 
    "configSchema", 
    "fields", 
    "schemas", 
    "tierListSchema", 
    "tierSchema", 
    "validate"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ArmorScaleModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "max", 
    "min"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ColorListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "noDamage", 
    "normalArmor", 
    "ricochet", 
    "spacedArmor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_reprArgs", 
    "blendingAlpha", 
    "blindColorList", 
    "colorList", 
    "getActualColorList", 
    "tierList"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel.getActualColorList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TIER_MAX_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TIER_MIN_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getTierModel", 
    "tier"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel.getTierModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "defaultVehicle", 
    "normalArmor", 
    "number", 
    "spacedArmor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ArmorScaleModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas - **IMPORTS** -> dict2model.fields (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel.getTierModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel.getActualColorList (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas - **IMPORTS** -> dict2model.validate (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ColorListModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas - **IMPORTS** -> dict2model.schemas (Runtime module namespace reference)