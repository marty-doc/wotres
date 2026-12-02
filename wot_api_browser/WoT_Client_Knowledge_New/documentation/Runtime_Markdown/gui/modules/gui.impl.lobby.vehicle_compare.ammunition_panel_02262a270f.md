# gui.impl.lobby.vehicle_compare.ammunition_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_compare.ammunition_panel
- **Objects:** 101
- **Updated:** 2026-12-02 11:14:02

## Objects

### gui.impl.lobby.vehicle_compare.ammunition_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_compare/ammunition_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AmmunitionPanelViewModel", 
    "BackportTooltipWindow", 
    "BaseSetupModel", 
    "CompareAmmunitionPanel", 
    "CompareAmmunitionPanelView", 
    "NONE_ID", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "cmp_helpers", 
    "future_async", 
    "getCmpSlotTooltipData", 
    "getSlotSpecTooltipData", 
    "setLastSlotAction", 
    "showCompareAmmunitionSelectorView", 
    "showDialog"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "ammunitionPanel", 
    "getAmmunitionPanelType", 
    "getIsDisabled", 
    "getIsMaintenanceEnabled", 
    "getIsReady", 
    "getLastSlotActionType", 
    "getRoleSkillSlotType", 
    "getVehicleCD", 
    "lastSlotAction", 
    "onEscKeyDown", 
    "roleSkillSlot", 
    "setIsDisabled", 
    "setIsMaintenanceEnabled", 
    "setIsReady", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.ammunitionPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getAmmunitionPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getIsMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getLastSlotActionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getRoleSkillSlotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.lastSlotAction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.roleSkillSlot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setIsMaintenanceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.BackportTooltipWindow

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

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_CompareAmmunitionPanelView__addListeners", 
    "_CompareAmmunitionPanelView__ammunitionPanel", 
    "_CompareAmmunitionPanelView__onDragDropSwap", 
    "_CompareAmmunitionPanelView__onEscKeyDown", 
    "_CompareAmmunitionPanelView__onPanelSectionSelected", 
    "_CompareAmmunitionPanelView__onPanelSlotClear", 
    "_CompareAmmunitionPanelView__onSlotAction", 
    "_CompareAmmunitionPanelView__onSpecializationSelect", 
    "_CompareAmmunitionPanelView__removeListeners", 
    "_CompareAmmunitionPanelView__sendDragAndDropSlotAction", 
    "_CompareAmmunitionPanelView__vehItem", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "update", 
    "updateSection", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onDragDropSwap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onEscKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onPanelSectionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onPanelSlotClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__sendDragAndDropSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName, currentLayout, leftID, rightID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.updateSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.NONE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.TOOLTIPS_CONSTANTS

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.TankSetupConstants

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

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.ammunition_panel.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.TankSetupConstants"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewFlags"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.getCmpSlotTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.getSlotSpecTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event, tooltipId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.setLastSlotAction

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_compare.ammunition_panel.showCompareAmmunitionSelectorView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.vehicle_compare.ammunition_panel.showDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.vehicle_compare.ammunition_panel.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewFlags - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getIsReady (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getVehicleCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setVehicleCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setIsMaintenanceEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getIsMaintenanceEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.setIsReady (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.AmmunitionPanelViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onDragDropSwap (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__sendDragAndDropSlotAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView.updateSection (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__addListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onPanelSlotClear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.CompareAmmunitionPanelView._CompareAmmunitionPanelView__onSlotAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_compare.ammunition_panel.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)