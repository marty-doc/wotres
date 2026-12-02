# grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner
- **Objects:** 107
- **Updated:** 2026-12-02 11:00:29

## Objects

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/banner_entry_point/grinch_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannerTooltipView", 
    "EventBannersContainer", 
    "GRINCH_HANGAR_ALIASES", 
    "GrinchEventBanner", 
    "IEventsService", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IPerformanceAnalyzer", 
    "Notifiable", 
    "PERFORMANCE_MAP", 
    "PerformanceRiskEnum", 
    "SELECTOR_BATTLE_TYPES", 
    "StandardEventBanner", 
    "absolute_import", 
    "dependency", 
    "grinch_banner_entry_point", 
    "isBannerSeen", 
    "isKnownBattleType", 
    "setBannerSeen", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState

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

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView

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

**Additional Topics:** User Interface, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView"
}

**Additional Topics:** User Interface, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GRINCH_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "NAME", 
    "_eventsService", 
    "_getTimeLeft", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_onUpdate", 
    "_performanceAnalyzer", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "hasRewards", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Timers and Scheduling

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.isBannerSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.isKnownBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.setBannerSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seen=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GRINCH_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner - **IMPORTS** -> grinch.gui.impl.lobby.banner_entry_point.grinch_banner_entry_point (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.title (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView._onLoading (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerTooltipView.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.finalize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntries (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.stopListening (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.startListening (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._onUpdate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner._getTimeLeft (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onClick (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventEndDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onAppear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.playAppearAnim (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.isMode (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.borderColor (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.hasRewards (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.bannerState (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.timerValue (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.prepare (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.eventStartDate (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.GrinchEventBanner.onDisappear (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.startNotification (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannersContainer.events (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.EventBannerState._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.banner_entry_point.grinch_event_banner.PerformanceRiskEnum._member_type_ (Runtime class dictionary)