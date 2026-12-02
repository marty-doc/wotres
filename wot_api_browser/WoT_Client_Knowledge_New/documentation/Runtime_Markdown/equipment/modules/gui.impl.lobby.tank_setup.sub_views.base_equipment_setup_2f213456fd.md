# gui.impl.lobby.tank_setup.sub_views.base_equipment_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.base_equipment_setup
- **Objects:** 49
- **Updated:** 2026-12-02 11:13:34

## Objects

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/base_equipment_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "DealBaseSetupSubView", 
    "IGuiLoader", 
    "R", 
    "dependency", 
    "partial", 
    "showModuleInfo"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseEquipmentSetupSubView__confirmDialogInShowing", 
    "_BaseEquipmentSetupSubView__gui", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onRevertItem", 
    "_onSelectItem", 
    "_onShowItemInfo", 
    "_onSwapSlots", 
    "_selectItem", 
    "_swapSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotID, slotID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getDealPanel", 
    "_onAutoRenewalChanged", 
    "_onDealCancelled", 
    "_onDealConfirmed", 
    "_removeListeners", 
    "_updateDealPanel", 
    "canQuit", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Localization and Text, Platform and System Integration

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Logging and Diagnostics, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.showModuleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCD, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.DealBaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseSetupModel.getSlots (Runtime class dictionary)