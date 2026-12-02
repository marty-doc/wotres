# story_mode.gui.impl.lobby.mission_selection_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.mission_selection_view
- **Objects:** 240
- **Updated:** 2026-12-02 11:22:58

## Objects

### story_mode.gui.impl.lobby.mission_selection_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/mission_selection_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "BasePrbView", 
    "DifficultyTooltip", 
    "ExtendedTextTooltip", 
    "GUI_SETTINGS", 
    "IGuiLoader", 
    "IItemsCache", 
    "INFO_PAGE_STORY_MODE", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "LogButtons", 
    "MainMenuPresenter", 
    "MissionId", 
    "MissionModel", 
    "MissionSelectionView", 
    "MissionSelectionViewModel", 
    "MissionTooltip", 
    "NOT_UI_CONDITIONS", 
    "PARALLAX_DEFAULT_SCALE", 
    "PATH_TO_CONFIGS", 
    "R", 
    "ResMgr", 
    "STORY_MODE_SOUND_SPACE", 
    "SelectMissionWindow", 
    "SequenceIDGenerator", 
    "TabsEnum", 
    "TaskModel", 
    "TaskStateEnum", 
    "VIEW_ALIAS", 
    "ViewStatus", 
    "WindowLayer", 
    "_getChunks", 
    "_logger", 
    "_readSection", 
    "_toJson", 
    "_totalSeconds", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "datetime", 
    "dependency", 
    "formatAndFillRewards", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "getEventVisited", 
    "getNonQuestBonuses", 
    "getSharedMenuItems", 
    "i18n", 
    "isLowPreset", 
    "isTaskCompleted", 
    "isUnlockedTaskShown", 
    "isWelcomeScreenSeen", 
    "json", 
    "logging", 
    "navigateTo", 
    "sendViewLoadedEvent", 
    "setEventVisited", 
    "setUnlockedTaskShown", 
    "showBrowserOverlayView", 
    "showEventWelcomeWindow", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.BackportTooltipWindow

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

### story_mode.gui.impl.lobby.mission_selection_view.BasePrbView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LAYOUT_ID", 
    "MODEL_CLASS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_quit", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.BasePrbView._quit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.BasePrbView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader"
}

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Vehicles

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.INFO_PAGE_STORY_MODE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPageStoryMode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.LogButtons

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.LogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.LogButtons"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_MainMenuPresenter__clansMenuItemExists", 
    "_MainMenuPresenter__lobbyContext", 
    "_MainMenuPresenter__onServerSettingsChanged", 
    "_MainMenuPresenter__removeClanIconFromMemory", 
    "_MainMenuPresenter__requestClanEmblem", 
    "_MainMenuPresenter__techTreeEventsListener", 
    "_MainMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_navigateTo", 
    "_onLoading", 
    "onClanEmblem32x32Received", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._navigateTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionId._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionId"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getDifficulty", 
    "getDisplayName", 
    "getIsCompleted", 
    "getLocked", 
    "getMissionId", 
    "setDifficulty", 
    "setDisplayName", 
    "setIsCompleted", 
    "setLocked", 
    "setMissionId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDisplayName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getMissionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDifficulty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDisplayName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setIsCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setMissionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "LAYOUT_ID", 
    "MODEL_CLASS", 
    "_COMMON_SOUND_SPACE", 
    "_HIDDEN_REWARDS", 
    "_MAX_BONUSES_IN_VIEW", 
    "_MissionSelectionView__getTaskState", 
    "_MissionSelectionView__onChangeTab", 
    "_MissionSelectionView__onDossiersResync", 
    "_MissionSelectionView__onMissionSelect", 
    "_MissionSelectionView__onMissionsDataUpdated", 
    "_MissionSelectionView__onSettingsUpdated", 
    "_MissionSelectionView__onTaskUnlocked", 
    "_MissionSelectionView__onViewStatusChanged", 
    "_MissionSelectionView__openAbout", 
    "_MissionSelectionView__readParallaxConfig", 
    "_MissionSelectionView__selectMission", 
    "_MissionSelectionView__updateMissionsModels", 
    "_MissionSelectionView__updateSelectedMission", 
    "_MissionSelectionView__updateSelectedMissionModel", 
    "_MissionSelectionView__updateTaskRewards", 
    "_MissionSelectionView__updateTasks", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_gui", 
    "_initialize", 
    "_itemsCache", 
    "_onBackgroundLoaded", 
    "_onLoaded", 
    "_onLoading", 
    "_quit", 
    "_setComponents", 
    "_storyModeCtrl", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "story_mode.gui.impl.lobby.base_prb_view.BasePrbView"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.MODEL_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__getTaskState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onChangeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onDossiersResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionsDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onTaskUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__openAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__readParallaxConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, model, isParallaxEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__selectMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, updateMissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateMissionsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, currentTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMission

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, missionConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTaskRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task, taskModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, missionConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onBackgroundLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._quit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._setComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "getIsParallaxEnabled", 
    "getIsTabsVisible", 
    "getMissions", 
    "getMissionsType", 
    "getModeId", 
    "getParallaxType", 
    "getSelectedMissionType", 
    "getSelectedTab", 
    "getTasks", 
    "getTasksType", 
    "onAboutClick", 
    "onChangeTab", 
    "onLoaded", 
    "onMissionSelect", 
    "onNavigate", 
    "onQuit", 
    "onSelectedMissionTaskUnlocked", 
    "parallax", 
    "selectedMission", 
    "setIsParallaxEnabled", 
    "setIsTabsVisible", 
    "setMissions", 
    "setModeId", 
    "setSelectedTab", 
    "setTasks"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsTabsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getParallaxType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasksType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.parallax

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.selectedMission

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsTabsVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setSelectedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.PARALLAX_DEFAULT_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.PATH_TO_CONFIGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/gui/parallax/configs.json

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.STORY_MODE_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow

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

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logAutoSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow"
}

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logMissionSelectClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow"
}

### story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow"
}

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TabsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EVENT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TabsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TabsEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getAnimationCounter", 
    "getDescription", 
    "getIsCompletedFirstTime", 
    "getIsUnlockedFirstTime", 
    "getRewards", 
    "getRewardsType", 
    "getSecondsBeforeUnlock", 
    "getTaskId", 
    "getTaskState", 
    "setAnimationCounter", 
    "setDescription", 
    "setIsCompletedFirstTime", 
    "setIsUnlockedFirstTime", 
    "setRewards", 
    "setSecondsBeforeUnlock", 
    "setTaskId", 
    "setTaskState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getAnimationCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Statistics and Analytics, Animation, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsCompletedFirstTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsUnlockedFirstTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getSecondsBeforeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setAnimationCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Statistics and Analytics, Animation, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsCompletedFirstTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsUnlockedFirstTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setSecondsBeforeUnlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "COMPLETED", 
    "LOCKED", 
    "UNCOMPLETED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.impl.lobby.mission_selection_view._getChunks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (count, name, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view._readSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.mission_selection_view._toJson

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inputData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view._totalSeconds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (endDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Maps and Environment, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.mission_selection_view.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.formatAndFillRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards, rewardsModel, idGenerator, bonusCache, maxBonusesInView)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Progression and Economy

### story_mode.gui.impl.lobby.mission_selection_view.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.g_playerEvents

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.getEventVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.mission_selection_view.getSharedMenuItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.isLowPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.isTaskCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progress, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.isUnlockedTaskShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.isWelcomeScreenSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.impl.lobby.mission_selection_view.navigateTo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.sendViewLoadedEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.setEventVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.setUnlockedTaskShown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.mission_selection_view.showEventWelcomeWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.impl.lobby.mission_selection_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

## Relationships

- story_mode.gui.impl.lobby.mission_selection_view.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.MissionTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow - **INHERITS** -> story_mode.uilogging.story_mode.loggers.MissionWindowLogger (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logTabChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logMissionSelectClick (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.SelectMissionWindow.logAutoSelect (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.isoformat (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.ctime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.replace (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.utctimetuple (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.utcoffset (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.utcnow (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.date (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.now (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.dst (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.astimezone (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.strptime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.fromtimestamp (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.utcfromtimestamp (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.combine (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.timetuple (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.time (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.timetz (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.datetime - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.datetime.tzname (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setModeId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getParallaxType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsParallaxEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedMissionType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setSelectedTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getSelectedTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.setIsTabsVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getTasksType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissionsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.selectedMission (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsParallaxEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.parallax (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getIsTabsVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionViewModel.getModeId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsCompletedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsUnlockedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setTaskId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setIsCompletedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getTaskId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setSecondsBeforeUnlock (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getIsUnlockedFirstTime (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getAnimationCounter (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getSecondsBeforeUnlock (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.setAnimationCounter (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.TaskModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskModel.getRewardsType (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionId - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionId - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionId._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> json (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **INHERITS** -> story_mode.gui.impl.lobby.base_prb_view.BasePrbView (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTaskRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onBackgroundLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__readParallaxConfig (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onViewStatusChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._quit (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateSelectedMissionModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onSettingsUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onTaskUnlocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionSelect (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onDossiersResync (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateMissionsModels (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__openAbout (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._setComponents (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onMissionsDataUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._getEvents (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__selectMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__updateTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__onChangeTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._onLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView._MissionSelectionView__getTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionSelectionView.MODEL_CLASS (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TaskStateEnum._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getIsCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDifficulty (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setIsCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDisplayName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.setDifficulty (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getDisplayName (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MissionModel - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MissionModel.getLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.waitForSync (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.items (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.update (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IItemsCache - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IItemsCache.onDisconnected (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.BasePrbView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.BasePrbView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.BasePrbView._quit (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.LogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.LogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.LogButtons - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.LogButtons._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.max (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.next (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> logging (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.DifficultyTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.mission_selection_view.TabsEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.TabsEnum - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.TabsEnum._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getCallbacks (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.viewModel (Runtime property descriptor)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__updateModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__requestClanEmblem (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._getEvents (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__clansMenuItemExists (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__onServerSettingsChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onPrbEntitySwitched (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter.onClanEmblem32x32Received (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._navigateTo (Runtime class dictionary)
- story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.mission_selection_view.MainMenuPresenter._MainMenuPresenter__removeClanIconFromMemory (Runtime class dictionary)