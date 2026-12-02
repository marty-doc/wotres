# story_mode.gui.impl.base_queue_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.base_queue_view
- **Objects:** 67
- **Updated:** 2026-12-02 11:22:54

## Objects

### story_mode.gui.impl.base_queue_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/base_queue_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseWaitQueueView", 
    "BigWorld", 
    "IStoryModeController", 
    "ViewImpl", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "safeCancelCallback"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onWaitQueueTimeout", 
    "_stopTimer", 
    "_timerCallback", 
    "startWaitQueue", 
    "storyModeCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.BaseWaitQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView._onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.BaseWaitQueueView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.BaseWaitQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView._onWaitQueueTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.BaseWaitQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView._stopTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.BaseWaitQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking, Timers and Scheduling

### story_mode.gui.impl.base_queue_view.BaseWaitQueueView.startWaitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.BaseWaitQueueView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.base_queue_view.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### story_mode.gui.impl.base_queue_view.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.base_queue_view.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.base_queue_view.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.base_queue_view.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.base_queue_view.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.base_queue_view.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.base_queue_view.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.base_queue_view.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.base_queue_view.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

### story_mode.gui.impl.base_queue_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

### story_mode.gui.impl.base_queue_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.base_queue_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### story_mode.gui.impl.base_queue_view.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

## Relationships

- story_mode.gui.impl.base_queue_view.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.base_queue_view.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView._finalize (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView._onWaitQueueTimeout (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView._onArenaCreated (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView._stopTimer (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView.startWaitQueue (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.base_queue_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.impl.base_queue_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.base_queue_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.base_queue_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.base_queue_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.base_queue_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)