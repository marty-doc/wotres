# gui.impl.lobby.tank_setup.sub_views.consumable_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.consumable_setup
- **Objects:** 33
- **Updated:** 2026-12-02 11:13:35

## Objects

### gui.impl.lobby.tank_setup.sub_views.consumable_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/consumable_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "ConsumableSetupSubView", 
    "ConsumableTabsController"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView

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

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotID, slotID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel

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

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._ConsumableSetupSubView__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._updateDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._ConsumableSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.ConsumableTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.consumable_setup.BaseSetupModel.getSlots (Runtime class dictionary)