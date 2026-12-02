# story_mode.gui.impl.lobby.base_prb_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.base_prb_view
- **Objects:** 95
- **Updated:** 2026-12-02 11:22:57

## Objects

### story_mode.gui.impl.lobby.base_prb_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/base_prb_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BasePrbView", 
    "IAppLoader", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_prbLoader", 
    "getLogger"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.BasePrbView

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.BasePrbView._quit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.BasePrbView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Damage and Destruction, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Crew and Skills, Entities and Components

### story_mode.gui.impl.lobby.base_prb_view.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IAppLoader"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController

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

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.lobby.base_prb_view.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewFlags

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.base_prb_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### story_mode.gui.impl.lobby.base_prb_view._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.lobby.base_prb_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### story_mode.gui.impl.lobby.base_prb_view.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

## Relationships

- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.base_prb_view.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOver (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenu (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.ViewImpl - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.ViewFlags - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.ViewFlags.getViewType (Runtime class dictionary)
- story_mode.gui.impl.lobby.base_prb_view.BasePrbView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.lobby.base_prb_view.BasePrbView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.base_prb_view.BasePrbView._quit (Runtime class dictionary)