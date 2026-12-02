# fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller
- **Objects:** 42
- **Updated:** 2026-12-02 10:59:40

## Objects

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/controllers/fun_random_ammo_groups_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmunitionPanelConstants", 
    "FunRandomHangarAmmunitionBlocksController", 
    "FunRandomHangarAmmunitionGroupsController", 
    "FunRandomLoadoutConstants", 
    "FunSubModesWatcher", 
    "GroupData", 
    "HangarAmmunitionGroupsController", 
    "SWITCHABLE_SECTIONS", 
    "TankSetupConstants", 
    "absolute_import", 
    "hasDesiredSubMode", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "NO_GROUP", 
    "OPTIONAL_DEVICES_AND_BOOSTERS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_updateFunRandomCustomAbilities", 
    "_updateFunRandomCustomShells"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomAbilities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomShells

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomHangarAmmunitionGroupsController__getSubModeGroups", 
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_isSwitchEnabled"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._FunRandomHangarAmmunitionGroupsController__getSubModeGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_ABILITIES_GROUP", 
    "FUN_RANDOM_CUSTOM_ABILITIES", 
    "FUN_RANDOM_CUSTOM_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GroupData(groupID, sections)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groupID", 
    "sections"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroupData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroupData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.groupID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.sections

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.hasDesiredSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.AmmunitionPanelConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_panel.blocks_controller.HangarAmmunitionBlocksController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomShells (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionBlocksController._updateFunRandomCustomAbilities (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomLoadoutConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController.prbDispatcher (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.HangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.TankSetupConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._make (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.groupID (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._replace (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData._asdict (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.GroupData.sections (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_panel.groups_controller.HangarAmmunitionGroupsController (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._FunRandomHangarAmmunitionGroupsController__getSubModeGroups (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.hangar.controllers.fun_random_ammo_groups_controller.FunRandomHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)