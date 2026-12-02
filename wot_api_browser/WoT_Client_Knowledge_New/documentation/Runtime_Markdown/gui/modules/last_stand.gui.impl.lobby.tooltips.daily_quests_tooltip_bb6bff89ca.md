# last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip
- **Objects:** 66
- **Updated:** 2026-12-02 11:21:02

## Objects

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/daily_quests_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DailyQuestsTooltip", 
    "DailyTooltipViewModel", 
    "ILSController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "fillRewardsForTooltips", 
    "getQuestFinishTimeLeft", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getAllDailyCompleted", 
    "getCompleted", 
    "getDescription", 
    "getName", 
    "getResetTime", 
    "getRewards", 
    "getRewardsType", 
    "setAllDailyCompleted", 
    "setCompleted", 
    "setDescription", 
    "setName", 
    "setResetTime", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getAllDailyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setAllDailyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Vehicles

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.fillRewardsForTooltips

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.getQuestFinishTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getAllDailyCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setResetTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.setAllDailyCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getResetTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyTooltipViewModel.getRewardsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip - **DECLARES_PROPERTY** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.tooltips.daily_quests_tooltip.DailyQuestsTooltip._onLoading (Runtime class dictionary)