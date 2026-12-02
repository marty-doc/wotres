# gui.impl.lobby.tank_setup.sub_views.opt_device_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.opt_device_setup
- **Objects:** 67
- **Updated:** 2026-12-02 11:13:35

## Objects

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/opt_device_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseEquipmentSetupSubView", 
    "BaseSetupModel", 
    "OptDeviceIntroductionController", 
    "OptDeviceSelectedFilters", 
    "OptDeviceSetupSubView", 
    "OptDeviceTabs", 
    "OptDeviceTabsController", 
    "getOptDeviceTabByItem", 
    "partial", 
    "showDeconstructionDeviceWindow", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView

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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotID, slotID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel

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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DELUXE_INTRO", 
    "INTRO_BY_TAB", 
    "MODERNIZED_INTRO", 
    "SETTINGS", 
    "TROPHY_INTRO", 
    "getIntroduction", 
    "itemsCache", 
    "setIntroductionValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.getIntroduction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tabName, hasItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.setIntroductionValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, introName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FIREPOWER", 
    "MOBILITY", 
    "STEALTH", 
    "SURVIVABILITY", 
    "_OptDeviceSelectedFilters__firepowerFilter", 
    "_OptDeviceSelectedFilters__mobilityFilter", 
    "_OptDeviceSelectedFilters__stealthFilter", 
    "_OptDeviceSelectedFilters__survivabilityFilter", 
    "changeFilter"
  ], 
  "bases": [
    "gui.impl.auxiliary.selected_filters.BaseSelectedFilters"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_OptDeviceSetupSubView__onDemountItem", 
    "_OptDeviceSetupSubView__onUpgradeItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_createFilter", 
    "_createTabsController", 
    "_introductionUpdate", 
    "_onDeconstructed", 
    "_onGetMoreCurrency", 
    "_onIntroPassed", 
    "_removeListeners", 
    "_selectItem", 
    "_setTab", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._introductionUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onDeconstructed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onGetMoreCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onIntroPassed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._setTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateItemByFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_OptDeviceTabsController__updateSpecial", 
    "_getAllProviders", 
    "_updateDeluxe", 
    "_updateModernized", 
    "_updateSimple", 
    "_updateTrophy", 
    "getDefaultTab", 
    "getTabCurrency", 
    "tabOrderKey"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._OptDeviceTabsController__updateSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, tabName, isFirst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._getAllProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateDeluxe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateModernized

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateSimple

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateTrophy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getTabCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.tabOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.getOptDeviceTabByItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.partial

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

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.showDeconstructionDeviceWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicles

### gui.impl.lobby.tank_setup.sub_views.opt_device_setup.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters - **INHERITS** -> gui.impl.auxiliary.selected_filters.BaseSelectedFilters (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters.changeFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__stealthFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__survivabilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__firepowerFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSelectedFilters._OptDeviceSelectedFilters__mobilityFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseTankSetupTabsController (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._getAllProviders (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getDefaultTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateModernized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateTrophy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateSimple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.getTabCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController.tabOrderKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._updateDeluxe (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabsController._OptDeviceTabsController__updateSpecial (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_equipment_setup.BaseEquipmentSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onDeconstructed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._introductionUpdate (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onDemountItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onIntroPassed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._onGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._OptDeviceSetupSubView__onUpgradeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._swapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._BaseEquipmentSetupSubView__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSelectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._selectItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseEquipmentSetupSubView._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.getIntroduction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.OptDeviceIntroductionController.setIntroductionValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.opt_device_setup.BaseSetupModel.getSlots (Runtime class dictionary)