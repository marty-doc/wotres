# gui.impl.lobby.tank_setup.interactors.opt_device

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.interactors.opt_device
- **Objects:** 75
- **Updated:** 2026-12-02 11:13:32

## Objects

### gui.impl.lobby.tank_setup.interactors.opt_device

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/interactors/opt_device.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ActionsFactory", 
    "AsyncReturn", 
    "BaseInteractor", 
    "BaseOptDeviceInteractor", 
    "BaseSetupModel", 
    "BuyAndExchangeStateEnum", 
    "NONE_ID", 
    "OptDeviceInteractor", 
    "TankSetupConstants", 
    "adisp", 
    "await_callback", 
    "showTankSetupExitConfirmDialog", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BaseInteractor__autoRenewal", 
    "_BaseInteractor__createAutoRenewal", 
    "_createAutoRenewal", 
    "_item", 
    "_itemsCache", 
    "affectsTTC", 
    "applyAutoRenewal", 
    "applyQuit", 
    "clear", 
    "confirm", 
    "getAutoRenewal", 
    "getChangedList", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getInteractingItem", 
    "getItem", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "hasItem", 
    "isPlayerLayout", 
    "itemUpdated", 
    "onAcceptComplete", 
    "onRevert", 
    "onSlotAction", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "updateFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._BaseInteractor__createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, skipApplyAutoRenewal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.itemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onSlotAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, onlyInstalled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "affectsTTC", 
    "getCurrentCategories", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getSetupLayout"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel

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

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BUY_CONTENT", 
    "BUY_NOT_REQUIRED", 
    "CAN_NOT_BUY", 
    "EXCHANGE_CONTENT", 
    "EXCHANGE_IN_PROCESS", 
    "EXCHANGE_NOT_REQUIRED", 
    "GOLD_NOT_ENOUGH", 
    "NEED_EXCHANGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptDeviceInteractor__canInstall", 
    "changeSlotItem", 
    "confirm", 
    "deconstructProcess", 
    "demountItem", 
    "demountProcess", 
    "getVehicleAfterInstall", 
    "revert", 
    "setItemInCurrentLayout", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateAmmunitionPanelChangedItems", 
    "updateFrom", 
    "upgradeModule"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.deconstructProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.setItemInCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.upgradeModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants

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

### gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.showTankSetupExitConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.opt_device.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.interactors.opt_device - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor.getCurrentCategories (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.opt_device - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseSetupModel.getSlots (Runtime class dictionary)