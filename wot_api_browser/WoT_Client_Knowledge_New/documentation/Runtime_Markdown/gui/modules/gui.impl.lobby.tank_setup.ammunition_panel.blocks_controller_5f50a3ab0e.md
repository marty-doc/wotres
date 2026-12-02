# gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller
- **Objects:** 39
- **Updated:** 2026-12-02 11:13:19

## Objects

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/blocks_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AmmunitionBlocksController", 
    "HangarAmmunitionBlocksController", 
    "ISettingsCore", 
    "ShellCounterMapping", 
    "TankSetupConstants", 
    "dependency", 
    "prbDispatcherProperty", 
    "tabUpdateFunc"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createViewModel", 
    "_updateBattleAbilities", 
    "_updateBattleBoosters", 
    "_updateConsumables", 
    "_updateOptDevices", 
    "_updateShells"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HangarAmmunitionBlocksController__isDisabled", 
    "_updateShells", 
    "prbDispatcher", 
    "settingsCore"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._updateShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ShellCounterMapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Statistics and Analytics, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.tabUpdateFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tabName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.BaseAmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._createViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateOptDevices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleBoosters (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateBattleAbilities (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.AmmunitionBlocksController._updateConsumables (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_blocks_controller.AmmunitionBlocksController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._updateShells (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController._HangarAmmunitionBlocksController__isDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.ShellCounterMapping - **INHERITS** -> __builtin__.dict (Runtime class __bases__)