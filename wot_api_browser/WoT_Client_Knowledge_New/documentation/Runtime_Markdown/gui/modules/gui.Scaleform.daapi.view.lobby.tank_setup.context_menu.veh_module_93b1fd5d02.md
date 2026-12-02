# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module
- **Objects:** 31
- **Updated:** 2026-12-02 11:02:13

## Objects

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/veh_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseItemContextMenu", 
    "BaseSetupModel", 
    "CMLabel", 
    "SequenceIDGenerator", 
    "TankSetupCMLabel", 
    "VehModuleItemContextMenu", 
    "absolute_import", 
    "option"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._sendPutOnSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, onId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.CMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.TankSetupCMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEMOUNT", 
    "DEMOUNT_FROM_SETUP", 
    "DEMOUNT_FROM_SETUPS", 
    "DESTROY", 
    "PUT_ON_FIRST", 
    "PUT_ON_LIST", 
    "PUT_ON_SECOND", 
    "PUT_ON_THIRD", 
    "SELECT", 
    "TAKE_OFF", 
    "UNLOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehModuleItemContextMenu__sqGen", 
    "select", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.VehModuleItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.TankSetupCMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.veh_module.BaseSetupModel.getSlots (Runtime class dictionary)