# grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip
- **Objects:** 88
- **Updated:** 2026-12-02 11:00:29

## Objects

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/event_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannerTooltipView", 
    "GrinchBannerEntryPointModel", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "_BANNER_STATE_TO_TOOLTIP_STATE", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView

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
    "_bannerState", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_isBattlesFinished", 
    "_isCompleted", 
    "_onLoading", 
    "_performanceRisk", 
    "_timerValue", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getDate", 
    "getEndDate", 
    "getFinishedLevelsCount", 
    "getMaxProgressionStep", 
    "getNextTimeEnable", 
    "getPerformanceRisk", 
    "getShowClaimableRewards", 
    "getState", 
    "setDate", 
    "setEndDate", 
    "setFinishedLevelsCount", 
    "setMaxProgressionStep", 
    "setNextTimeEnable", 
    "setPerformanceRisk", 
    "setShowClaimableRewards", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getFinishedLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getMaxProgressionStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getNextTimeEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getPerformanceRisk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getShowClaimableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setFinishedLevelsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setMaxProgressionStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setNextTimeEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setPerformanceRisk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setShowClaimableRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLESFINISHED", 
    "COMPLETED", 
    "FROZEN", 
    "INPROGRESS", 
    "INTRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

## Relationships

- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerState._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getPerformanceRisk (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setPerformanceRisk (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setFinishedLevelsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getMaxProgressionStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getShowClaimableRewards (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setMaxProgressionStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getFinishedLevelsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getNextTimeEnable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setShowClaimableRewards (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.setNextTimeEnable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.GrinchBannerEntryPointModel.getDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.State._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.EventBannerTooltipView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)