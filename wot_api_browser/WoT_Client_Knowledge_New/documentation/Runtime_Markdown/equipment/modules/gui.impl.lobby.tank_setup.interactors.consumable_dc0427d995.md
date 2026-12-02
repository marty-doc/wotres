# gui.impl.lobby.tank_setup.interactors.consumable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.interactors.consumable
- **Objects:** 54
- **Updated:** 2026-12-02 11:13:31

## Objects

### gui.impl.lobby.tank_setup.interactors.consumable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/interactors/consumable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseAutoRenewal", 
    "BaseConsumableInteractor", 
    "BaseEquipmentInteractor", 
    "BaseSetupModel", 
    "ConsumableAutoRenewal", 
    "ConsumableInteractor", 
    "TankSetupConstants", 
    "VehicleAutoEquipProcessor", 
    "adisp_process", 
    "await_callback", 
    "decorators", 
    "shop", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.changeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.setLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor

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

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetInstalledIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor"
}

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getValue", 
    "processVehicleAutoRenewal"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal"
}

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.VehicleAutoEquipProcessor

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

**Additional Topics:** Vehicles, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.consumable.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.consumable.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.interactors.consumable - **IMPORTS** -> gui.shop (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.VehicleAutoEquipProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseSetupModel.getSlots (Runtime class dictionary)