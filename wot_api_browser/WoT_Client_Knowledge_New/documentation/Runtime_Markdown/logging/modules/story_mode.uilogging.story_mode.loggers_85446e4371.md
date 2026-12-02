# story_mode.uilogging.story_mode.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/story_mode.uilogging.story_mode.loggers
- **Objects:** 104
- **Updated:** 2026-12-02 11:23:03

## Objects

### story_mode.uilogging.story_mode.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/uilogging/story_mode/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BaseMetricsLogger", 
    "BaseVideoLogger", 
    "EntryPointLogger", 
    "EventEntryPointTooltipLogger", 
    "EventWelcomeViewLogger", 
    "Features", 
    "IItemsCache", 
    "IStoryModeController", 
    "IntroVideoLogger", 
    "LogActions", 
    "LogBattleResultStats", 
    "LogButtons", 
    "LogWindows", 
    "MetricsLogger", 
    "MissionWindowLogger", 
    "NewbieAdvertisingViewLogger", 
    "NewbieEntryPointLogger", 
    "NewbieEntryPointTooltipLogger", 
    "OutroVideoLogger", 
    "PostBattleWindowLogger", 
    "SelectMissionWindow", 
    "SelectorCardLogger", 
    "TOOLTIP_MIN_VIEW_TIME", 
    "TasksCompletedWarningLogger", 
    "WindowBehindGameLoadingLogger", 
    "WindowLogger", 
    "_getBattlesInfo", 
    "absolute_import", 
    "dependency", 
    "gameLoading", 
    "json", 
    "noexcept", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.BaseMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_item", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.BaseVideoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logVideoStarted"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.BaseVideoLogger.logVideoStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.BaseVideoLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.EntryPointLogger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.EntryPointLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.EntryPointLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### story_mode.uilogging.story_mode.loggers.EventWelcomeViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.uilogging.story_mode.loggers.Features

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ONBOARDING", 
    "STORY_MODE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.Features._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.Features"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.uilogging.story_mode.loggers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.uilogging.story_mode.loggers.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### story_mode.uilogging.story_mode.loggers.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### story_mode.uilogging.story_mode.loggers.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.uilogging.story_mode.loggers.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.uilogging.story_mode.loggers.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.IntroVideoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseVideoLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AUTO_SELECT", 
    "CLICK", 
    "CLOSE", 
    "GAME_LOADING_CLOSE", 
    "OPEN", 
    "PLAY", 
    "SHOW", 
    "WATCHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.LogActions"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogBattleResultStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LOST", 
    "WIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogBattleResultStats._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.LogBattleResultStats"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.LogButtons"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.LogWindows

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "COMPLETED_TASKS_WARNING", 
    "CONGRATULATIONS", 
    "ENTRY_POINT", 
    "ENTRY_POINT_EVENT", 
    "ENTRY_POINT_TOOLTIP", 
    "ENTRY_POINT_TOOLTIP_EVENT", 
    "EPILOGUE", 
    "ESCAPE_MENU", 
    "EVENT_WELCOME", 
    "HELP", 
    "INFO_PAGE", 
    "INTRO_VIDEO", 
    "MISSION_SELECTION", 
    "MODE_SELECTOR_CARD", 
    "NEWBIE_ADVERTISING", 
    "OUTRO_VIDEO", 
    "POST_BATTLE", 
    "PRE_BATTLE", 
    "QUEUE", 
    "SETTINGS_MENU", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.uilogging.story_mode.loggers.LogWindows._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.LogWindows"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.uilogging.story_mode.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MetricsLogger"
}

### story_mode.uilogging.story_mode.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.MissionWindowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.MissionWindowLogger.logOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.MissionWindowLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.NewbieAdvertisingViewLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.OutroVideoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseVideoLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.MissionWindowLogger"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger.logOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "logAutoSelect", 
    "logMissionSelectClick", 
    "logTabChanged"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.MissionWindowLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectMissionWindow"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logMissionSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectMissionWindow"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectMissionWindow"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.uilogging.story_mode.loggers.SelectorCardLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "logInfoClick", 
    "logSelfClick"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logInfoClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectorCardLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logSelfClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.SelectorCardLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.TOOLTIP_MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.TasksCompletedWarningLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

### story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logGameLoadingClose"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger.logGameLoadingClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.WindowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_isOpened", 
    "logButtonShown", 
    "logClick", 
    "logClose", 
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.BaseMetricsLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.WindowLogger.logButtonShown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.WindowLogger.logClick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.WindowLogger.logClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers.WindowLogger.logOpen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.uilogging.story_mode.loggers.WindowLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.uilogging.story_mode.loggers._getBattlesInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.uilogging.story_mode.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- story_mode.uilogging.story_mode.loggers.WindowLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.WindowLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.WindowLogger.logClose (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.WindowLogger.logClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.WindowLogger.logOpen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.WindowLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.WindowLogger.logButtonShown (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EventWelcomeViewLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.BaseVideoLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.BaseVideoLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.BaseVideoLogger.logVideoStarted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow - **INHERITS** -> story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logTabChanged (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logMissionSelectClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectMissionWindow - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.SelectMissionWindow.logAutoSelect (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EntryPointLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.EntryPointLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.EntryPointLogger.logClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.LogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogButtons - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.LogButtons._member_type_ (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IItemsCache.items (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IItemsCache.update (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IItemsCache.fini (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IItemsCache.init (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IItemsCache - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers - **IMPORTS** -> gui.game_loading.loading (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers.IntroVideoLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseVideoLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.missions (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.settings (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.IStoryModeController - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.OutroVideoLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseVideoLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.WindowBehindGameLoadingLogger.logGameLoadingClose (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.LogBattleResultStats - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogBattleResultStats - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogBattleResultStats - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.LogBattleResultStats._member_type_ (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.Features - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.Features - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.Features - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.Features._member_type_ (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.LogWindows - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogWindows - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogWindows - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.LogWindows._member_type_ (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.MetricsLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.MetricsLogger.log (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MetricsLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.MetricsLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.start (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.EventEntryPointTooltipLogger.stop (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.start (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.NewbieEntryPointTooltipLogger.stop (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectorCardLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.BaseMetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.SelectorCardLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logSelfClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.SelectorCardLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.SelectorCardLogger.logInfoClick (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.PostBattleWindowLogger.logOpen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.BaseMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers - **IMPORTS** -> json (Runtime module namespace reference)
- story_mode.uilogging.story_mode.loggers.TasksCompletedWarningLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.MissionWindowLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.MissionWindowLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.MissionWindowLogger.logOpen (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieAdvertisingViewLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogActions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.LogActions - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.LogActions._member_type_ (Runtime class dictionary)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger - **DECLARES_METHOD** -> story_mode.uilogging.story_mode.loggers.NewbieEntryPointLogger.logClick (Runtime class dictionary)