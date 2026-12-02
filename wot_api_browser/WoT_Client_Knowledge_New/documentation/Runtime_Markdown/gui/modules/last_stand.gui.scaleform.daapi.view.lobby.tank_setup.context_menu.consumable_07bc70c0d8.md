# last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable
- **Objects:** 44
- **Updated:** 2026-12-02 11:21:28

## Objects

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ActionTypes", 
    "ActionsFactory", 
    "BaseSetupModel", 
    "HangarConsumableSlotContextMenu", 
    "LSHangarConsumableSlotContextMenu", 
    "LSTankSetupConstants", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "consumableDecorator", 
    "getLSConsumables", 
    "showModuleInfo"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.ActionTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BUY_AND_INSTALL_LS_CONSUMABLES_ACTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel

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

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_putOnAction", 
    "_sqGen", 
    "_unloadAction", 
    "buyMore", 
    "takeOffFromSlot", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._unloadAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.takeOffFromSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_putOnAction", 
    "_showInfo", 
    "_sqGen", 
    "_unloadAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._doPutOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getVehicleItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._putOnAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._unloadAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSTankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.consumableDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (originalClass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.getLSConsumables

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.showModuleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCD, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.ActionTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._doPutOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._putOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.unload (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._initFlashValues (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._unloadAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.takeOffFromSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.buyMore (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSTankSetupConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.tabs (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlotsType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getFilterType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel._initialize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getTabsType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.filter (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.dealPanel (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSlots (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlots (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._doPutOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._showInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._unloadAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._putOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)