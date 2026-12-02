# gui.impl.lobby.tank_setup.interactors.base_equipment

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.interactors.base_equipment
- **Objects:** 61
- **Updated:** 2026-12-02 11:13:31

## Objects

### gui.impl.lobby.tank_setup.interactors.base_equipment

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/interactors/base_equipment.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseEquipmentInteractor", 
    "BaseInteractor", 
    "BaseSetupModel", 
    "BuyAndExchangeStateEnum", 
    "NONE_ID", 
    "showTankSetupExitConfirmDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.AsyncReturn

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

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor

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

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor._resetInstalledIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor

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

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor._BaseInteractor__createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.applyAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, skipApplyAutoRenewal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** Vehicles, User Interface

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.hasItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.itemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.onSlotAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, onlyInstalled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel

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

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.BuyAndExchangeStateEnum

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

### gui.impl.lobby.tank_setup.interactors.base_equipment.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.base_equipment.BuyAndExchangeStateEnum"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.showTankSetupExitConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.base_equipment.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor._resetInstalledIndices (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseSetupModel.getSlots (Runtime class dictionary)