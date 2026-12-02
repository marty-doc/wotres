# gui.impl.lobby.tank_setup.interactors.battle_booster

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.interactors.battle_booster
- **Objects:** 54
- **Updated:** 2026-12-02 11:13:31

## Objects

### gui.impl.lobby.tank_setup.interactors.battle_booster

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/interactors/battle_booster.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseAutoRenewal", 
    "BaseBattleBoosterInteractor", 
    "BaseEquipmentInteractor", 
    "BaseSetupModel", 
    "BattleBoosterAutoRenewal", 
    "BattleBoosterInteractor", 
    "TankSetupConstants", 
    "VehicleAutoBattleBoosterEquipProcessor", 
    "adisp_process", 
    "await_callback", 
    "decorators", 
    "shop", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_value", 
    "_vehicle", 
    "changeValue", 
    "getLocalValue", 
    "getValue", 
    "processVehicleAutoRenewal", 
    "setLocalValue", 
    "updateVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.changeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.setLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, Battle Logic, User Interface

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_installedIndices", 
    "_playerLayout", 
    "_resetInstalledIndices", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "buyMore", 
    "changeSlotItem", 
    "getPlayerLayout", 
    "revertSlot", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetInstalledIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor"
}

### gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants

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

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants"
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.VehicleAutoBattleBoosterEquipProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.interactors.battle_booster.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.impl.lobby.tank_setup.interactors.battle_booster.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.interactors.battle_booster - **IMPORTS** -> gui.shop (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.VehicleAutoBattleBoosterEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseSetupModel.getSlots (Runtime class dictionary)