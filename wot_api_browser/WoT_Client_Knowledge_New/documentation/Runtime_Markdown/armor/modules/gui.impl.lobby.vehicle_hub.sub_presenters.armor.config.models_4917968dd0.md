# gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models
- **Objects:** 9
- **Updated:** 2026-12-02 11:14:06

## Objects

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ArmorScaleModel", 
    "ColorListModel", 
    "ConfigModel", 
    "TierListModel", 
    "TierModel", 
    "absolute_import", 
    "models", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ArmorScaleModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ColorListModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel.getActualColorList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel.getTierModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierModel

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

- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ArmorScaleModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models - **IMPORTS** -> dict2model.models (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel.getActualColorList (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel.getTierModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ColorListModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)