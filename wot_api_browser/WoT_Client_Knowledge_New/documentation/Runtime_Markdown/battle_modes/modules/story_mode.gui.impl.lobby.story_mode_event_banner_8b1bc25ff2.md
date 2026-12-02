# story_mode.gui.impl.lobby.story_mode_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.story_mode_event_banner
- **Objects:** 110
- **Updated:** 2026-12-02 11:22:58

## Objects

### story_mode.gui.impl.lobby.story_mode_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/story_mode_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "EntryPointLogger", 
    "EventBannerState", 
    "EventBannerTooltip", 
    "EventBannersContainer", 
    "IStoryModeController", 
    "NewbieBannerTooltip", 
    "NewbieEntryPointLogger", 
    "ONE_DAY", 
    "ONE_MINUTE", 
    "R", 
    "StandardEventBanner", 
    "StoryModeEventBanner", 
    "StoryModeNewbieBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getEventEntryPointShown", 
    "getEventVisited", 
    "getNewbieEntryPointAnimationSeenId", 
    "getServerUTCTime", 
    "getTimestampFromUTC", 
    "setEventEntryPointShown", 
    "setNewbieEntryPointAnimationSeenId", 
    "settingsSchema", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logClick"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logClick"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### story_mode.gui.impl.lobby.story_mode_event_banner.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "_onSettingsUpdated", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner._onSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.getEventEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.getEventVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.getNewbieEntryPointAnimationSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.getTimestampFromUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStructInUTC)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.setEventEntryPointShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.story_mode_event_banner.setNewbieEntryPointAnimationSeenId

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.title (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EntryPointLogger.logClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.borderColor (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.introDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.bannerState (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.inProgressDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.onClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.playAppearAnim (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeNewbieBanner.isMode (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.NewbieBannerTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.NewbieEntryPointLogger.logClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannersContainer.events (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.introDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner._onSettingsUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onAppear (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.playAppearAnim (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.isMode (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.borderColor (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.bannerState (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.inProgressDescription (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.timerValue (Runtime property descriptor)
- story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.StoryModeEventBanner.onDisappear (Runtime class dictionary)
- story_mode.gui.impl.lobby.story_mode_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.story_mode_event_banner - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.story_mode_event_banner.EventBannerState._initialize (Runtime class dictionary)