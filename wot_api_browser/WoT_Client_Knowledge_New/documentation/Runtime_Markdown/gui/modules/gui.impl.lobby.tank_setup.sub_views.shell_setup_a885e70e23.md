# gui.impl.lobby.tank_setup.sub_views.shell_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.shell_setup
- **Objects:** 45
- **Updated:** 2026-12-02 11:13:36

## Objects

### gui.impl.lobby.tank_setup.sub_views.shell_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/shell_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseSetupModel", 
    "DealBaseSetupSubView", 
    "ShellDealPanel", 
    "ShellSetupSubView", 
    "ShellTabsController", 
    "getShellsLoadSize", 
    "partial", 
    "showModuleInfo", 
    "sound_helpers"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel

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

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "addItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ShellSetupSubView__onItemsSyncCompleted", 
    "_ShellSetupSubView__onShellUpdate", 
    "_ShellSetupSubView__onShowItemInfo", 
    "_ShellSetupSubView__onSwapSlots", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createTabsController", 
    "_getDealPanel", 
    "_removeListeners", 
    "_updateSlots", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getAllProviders", 
    "_updateDefault", 
    "getDefaultTab"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._updateDefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.getShellsLoadSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.partial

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.shell_setup.showModuleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCD, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController._updateDefault (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.DealBaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup - **IMPORTS** -> gui.shared.sound_helpers (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onItemsSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._ShellSetupSubView__onShellUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.ShellDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.shell_setup.BaseSetupModel.getSlots (Runtime class dictionary)