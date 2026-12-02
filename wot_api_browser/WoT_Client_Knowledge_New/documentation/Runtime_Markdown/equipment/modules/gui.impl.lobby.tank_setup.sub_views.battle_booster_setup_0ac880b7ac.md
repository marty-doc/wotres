# gui.impl.lobby.tank_setup.sub_views.battle_booster_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.battle_booster_setup
- **Objects:** 36
- **Updated:** 2026-12-02 11:13:35

## Objects

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/battle_booster_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "BattleBoosterSetupSubView", 
    "BattleBoosterTabs", 
    "BattleBoostersTabsController"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView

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

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotID, slotID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel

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

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleBoosterSetupSubView__onAdd", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "revertItem", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView._BattleBoosterSetupSubView__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CREW", 
    "OPT_DEVICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateCrew", 
    "_updateOptDevice", 
    "getDefaultTab", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController._updateCrew

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController._updateOptDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController"
}

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController"
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView._BattleBoosterSetupSubView__onAdd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController._updateOptDevice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoostersTabsController._updateCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BattleBoosterTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.battle_booster_setup.BaseSetupModel.getSlots (Runtime class dictionary)