# gui.impl.lobby.tank_setup.interactors.shell

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.interactors.shell
- **Objects:** 90
- **Updated:** 2026-12-02 11:13:32

## Objects

### gui.impl.lobby.tank_setup.interactors.shell

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/interactors/shell.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ActionsFactory", 
    "AsyncReturn", 
    "BaseAutoRenewal", 
    "BaseInteractor", 
    "BaseSetupModel", 
    "BuyAndExchangeStateEnum", 
    "ShellAutoRenewal", 
    "ShellInteractor", 
    "TankSetupConstants", 
    "VehicleAutoLoadProcessor", 
    "ZERO_MONEY", 
    "_hasChanged", 
    "adisp", 
    "await_callback", 
    "decorators", 
    "getVehicleShellsLayoutPrice", 
    "izip", 
    "showExitFromShellsDialog", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.changeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.setLocalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._BaseInteractor__createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, skipApplyAutoRenewal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.itemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onSlotAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, onlyInstalled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.processVehicleAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeSlotsOrderByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newShellIntCDsOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentShellSlotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.VehicleAutoLoadProcessor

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

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.tank_setup.interactors.shell._hasChanged

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (leftLayout, rightLayout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.getVehicleShellsLayoutPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

### gui.impl.lobby.tank_setup.interactors.shell.izip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.izip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.interactors.shell.izip"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.showExitFromShellsDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.tank_setup.interactors.shell.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.interactors.shell.VehicleAutoLoadProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseAutoRenewal (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.changeValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.processVehicleAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.getLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseAutoRenewal.setLocalValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.interactors.shell.izip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.izip - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.izip.next (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BuyAndExchangeStateEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._BaseInteractor__createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.itemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInteractingItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onRevert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.applyAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.getAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.interactors.shell.BaseInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.interactors.shell - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)