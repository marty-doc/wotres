# last_stand.gui.impl.lobby.widgets.ls_loadout

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.widgets.ls_loadout
- **Objects:** 210
- **Updated:** 2026-12-02 11:21:09

## Objects

### last_stand.gui.impl.lobby.widgets.ls_loadout

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/ls_loadout.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "AmmunitionPanelModel", 
    "BackportTooltipWindow", 
    "BaseSetupModel", 
    "CONSUMABLES_VIEW_ENTER", 
    "CONSUMABLES_VIEW_EXIT", 
    "ConsumableTabs", 
    "ConsumablesPresenter", 
    "EquipmentsPresenter", 
    "ExtAmmoPanelView", 
    "InstructionsPresenter", 
    "LSConsumableInteractor", 
    "LSConsumableProvider", 
    "LSHangarAmmunitionGroupsController", 
    "LSTankSetupConstants", 
    "LS_ABILITY_TOOLTIP", 
    "LS_MAIN_SHELL", 
    "LastStandConsumablesPresenter", 
    "LastStandLoadoutPresenter", 
    "LastStandPresetSwitcher", 
    "LoadoutEntityProvider", 
    "LoadoutParams", 
    "LoadoutPresenter", 
    "R", 
    "ShellsPresenter", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "TooltipData", 
    "ViewComponent", 
    "_LastStandLoadoutStatesObserver", 
    "_LoadoutStatesObserver", 
    "_PRESET_GROUP_SECTIONS", 
    "_TOOLTIPS_OVERRIDES", 
    "absolute_import", 
    "g_currentVehicle", 
    "getCurrentPreset", 
    "getSettings", 
    "playSound", 
    "showModuleInfo", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.AccountSettingsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmoPanelSwitchPreset

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NO_SLOT_SELECTED", 
    "_initialize", 
    "getGroups", 
    "getGroupsType", 
    "getHasVehSkillTree", 
    "getIsDisabled", 
    "getSelectedSection", 
    "getSelectedSlot", 
    "getVehicleId", 
    "onChangeSetupIndex", 
    "onOpenSlotSpecDialog", 
    "setGroups", 
    "setHasVehSkillTree", 
    "setIsDisabled", 
    "setSelectedSection", 
    "setSelectedSlot", 
    "setVehicleId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroupsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getHasVehSkillTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

**Additional Topics:** Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setHasVehSkillTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setVehicleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

**Additional Topics:** Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.CONSUMABLES_VIEW_ENTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_consumables_enter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.CONSUMABLES_VIEW_EXIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ev_last_stand_consumables_exit

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumableTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEFAULT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConsumablesPresenter__onAdd", 
    "_ConsumablesPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._ConsumablesPresenter__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_EquipmentsPresenter__itemsCache", 
    "_EquipmentsPresenter__onDeconstructed", 
    "_EquipmentsPresenter__onDemountItem", 
    "_EquipmentsPresenter__onGetMoreCurrency", 
    "_EquipmentsPresenter__onUpgradeItem", 
    "_EquipmentsPresenter__onWotPlusStatusChanged", 
    "_EquipmentsPresenter__wallet", 
    "_EquipmentsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onSwitch"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.panel.ammunition.ammunition_panel_model.AmmunitionPanelModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_InstructionsPresenter__onAdd", 
    "_InstructionsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._InstructionsPresenter__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIRM_ACTION", 
    "_createAutoRenewal", 
    "confirm", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCLUDE_TAGS", 
    "INCLUDE_TAGS", 
    "_getItemCriteria", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_getPreset", 
    "_guiLoader", 
    "_setPreset", 
    "finalize", 
    "setNextPreset"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (presetNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.setNextPreset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSTankSetupConstants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LS_ABILITY_TOOLTIP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsAbility

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LS_MAIN_SHELL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsMainShell

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_onLSInventoryUpdate", 
    "_onShowItemInfo", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onLSInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LastStandPresetSwitcher__onSwitch", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._LastStandPresetSwitcher__onSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.setInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.updateDataProviderItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "groupId", 
    "sectionName", 
    "slotIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_LoadoutPresenter__canChangeVehicle", 
    "_LoadoutPresenter__createVehicleCopy", 
    "_LoadoutPresenter__createVehicleItem", 
    "_LoadoutPresenter__doChangeSetupIndex", 
    "_LoadoutPresenter__getVehicle", 
    "_LoadoutPresenter__isAmmunitionPanelDisabled", 
    "_LoadoutPresenter__isNewSetupLayoutIndexValid", 
    "_LoadoutPresenter__itemsCache", 
    "_LoadoutPresenter__loadoutController", 
    "_LoadoutPresenter__onAcceptComplete", 
    "_LoadoutPresenter__onCacheResync", 
    "_LoadoutPresenter__onChangeSetupIndex", 
    "_LoadoutPresenter__onDoLeaveAction", 
    "_LoadoutPresenter__onItemUpdated", 
    "_LoadoutPresenter__onKickedFromPrebattle", 
    "_LoadoutPresenter__onMembersUpdate", 
    "_LoadoutPresenter__onPanelSlotSelect", 
    "_LoadoutPresenter__onPrebattleLeft", 
    "_LoadoutPresenter__onRevert", 
    "_LoadoutPresenter__onSpecializationSelect", 
    "_LoadoutPresenter__onVehicleChanged", 
    "_LoadoutPresenter__platoonCtrl", 
    "_LoadoutPresenter__setCurrentSection", 
    "_LoadoutPresenter__updateModel", 
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getChildComponents", 
    "_getEquipmentsPairs", 
    "_getEvents", 
    "_getGroupController", 
    "_getListeners", 
    "_onLoading", 
    "_recreateVehicleSetups", 
    "_updateAmmunitionGroupsController", 
    "createToolTip", 
    "getSlotSelectionObserver", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, sectionName, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__setCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEquipmentsPairs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getGroupController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._recreateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._updateAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.getSlotSelectionObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellsPresenter__createShellItem", 
    "_ShellsPresenter__exchangeRates", 
    "_ShellsPresenter__fillShellItemPriceModel", 
    "_ShellsPresenter__itemsCache", 
    "_ShellsPresenter__onShellUpdate", 
    "_ShellsPresenter__updateShellItem", 
    "_ShellsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getDealPanel", 
    "_getEvents", 
    "_onSlotAction", 
    "_onSwapSlots", 
    "_setHasChanges", 
    "_updateModel", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__createShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell, installedShell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellItemPrice, itemPriceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__onShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__updateShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellModels, shellModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._setHasChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter.isShellState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isWulfTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialArgs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.tooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_stateID", 
    "onEnterState", 
    "onStateChanged"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver._stateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LoadoutStatesObserver__loadoutController", 
    "_stateID", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver._stateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### last_stand.gui.impl.lobby.widgets.ls_loadout.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### last_stand.gui.impl.lobby.widgets.ls_loadout.getCurrentPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.getSettings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.widgets.ls_loadout.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### last_stand.gui.impl.lobby.widgets.ls_loadout.showModuleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCD, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- last_stand.gui.impl.lobby.widgets.ls_loadout.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._LastStandPresetSwitcher__onSwitch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumableTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setVehicleId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroupsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setHasVehSkillTree (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getHasVehSkillTree (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getVehicleId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver._stateID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onEnterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.isObservingState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onLSInventoryUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onShowItemInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getDealPanel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter.isShellState (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._setHasChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSlotAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.tabs (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlotsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getFilterType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getTabsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.filter (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.dealPanel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver._stateID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onEnterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._VIEW_MODEL (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.updateFrom (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.revert (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider._getItemCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider.createSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.setNextPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._setPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialArgs (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isWulfTooltip (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialAlias (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.tooltip (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._onRevertItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._ConsumablesPresenter__onAdd (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSTankSetupConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._onRevertItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateInteractor (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._InstructionsPresenter__onAdd (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEquipmentsPairs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__setCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onAcceptComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onRevert (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleCopy (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__getVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._recreateVehicleSetups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getGroupController (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._updateAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._VIEW_MODEL (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getBackportTooltipData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__canChangeVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onItemUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.getSlotSelectionObserver (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onMembersUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView - **INHERITS** -> gui.impl.gen.view_models.views.lobby.loadout.panel.ammunition.ammunition_panel_model.AmmunitionPanelModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout - **IMPORTS** -> typing (Runtime module namespace reference)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmoPanelSwitchPreset - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AccountSettingsKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.clear (Runtime class dictionary)