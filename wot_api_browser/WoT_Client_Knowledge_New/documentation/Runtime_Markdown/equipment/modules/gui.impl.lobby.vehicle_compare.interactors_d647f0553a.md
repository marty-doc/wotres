# gui.impl.lobby.vehicle_compare.interactors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.interactors
- **Objects:** 52
- **Updated:** 2026-12-02 11:14:03

## Objects

### gui.impl.lobby.vehicle_compare.interactors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/interactors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseBattleBoosterInteractor", 
    "BaseConsumableInteractor", 
    "BaseOptDeviceInteractor", 
    "BaseSetupModel", 
    "CompareBattleBoosterInteractor", 
    "CompareConsumableInteractor", 
    "CompareInteractingItem", 
    "CompareOptDeviceInteractor", 
    "Event", 
    "InteractingItem", 
    "NONE_ID", 
    "_sendSelectSlotAction", 
    "_sendSwapSlotAction", 
    "cmp_helpers"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor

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

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor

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

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor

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

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel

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

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "changeSlotItem", 
    "revertSlot", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor"
}

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "changeSlotItem", 
    "revertSlot", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "onSelected"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "changeSlotItem", 
    "revertSlot", 
    "swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.revertSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_InteractingItem__item", 
    "_itemsCache", 
    "clear", 
    "getItem", 
    "onAcceptComplete", 
    "onItemUpdated", 
    "onRevert", 
    "onSlotAction", 
    "setItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.InteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.InteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.InteractingItem.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.interactors.InteractingItem"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors._sendSelectSlotAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (interactor, slotID, itemIntCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.vehicle_compare.interactors._sendSwapSlotAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (interactor, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseBattleBoosterInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseOptDeviceInteractor.getCurrentCategories (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base_equipment.BaseEquipmentInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseConsumableInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.InteractingItem (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareInteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.InteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.InteractingItem.setItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.InteractingItem - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.InteractingItem.getItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareBattleBoosterInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareOptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.revertSlot (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.CompareConsumableInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.interactors.BaseSetupModel.getSlots (Runtime class dictionary)