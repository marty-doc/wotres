# story_mode.skeletons.story_mode_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/story_mode.skeletons.story_mode_controller
- **Objects:** 55
- **Updated:** 2026-12-02 11:23:02

## Objects

### story_mode.skeletons.story_mode_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/skeletons/story_mode_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGameController", 
    "IStoryModeController", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onServerReplayEntering

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IGameController.onServerReplayExiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IGameController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController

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

### story_mode.skeletons.story_mode_controller.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.skeletons.story_mode_controller.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### story_mode.skeletons.story_mode_controller.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### story_mode.skeletons.story_mode_controller.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.skeletons.story_mode_controller.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.skeletons.story_mode_controller.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### story_mode.skeletons.story_mode_controller.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Resources and Configuration

### story_mode.skeletons.story_mode_controller.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.skeletons.story_mode_controller.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.skeletons.story_mode_controller.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.skeletons.story_mode_controller.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.skeletons.story_mode_controller.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

## Relationships

- story_mode.skeletons.story_mode_controller.IGameController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.fini (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.init (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onConnected (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onDisconnected (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IGameController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IGameController.onLobbyInited (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.missions (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.settings (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.skeletons.story_mode_controller.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller.IStoryModeController - **DECLARES_METHOD** -> story_mode.skeletons.story_mode_controller.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.skeletons.story_mode_controller - **IMPORTS** -> typing (Runtime module namespace reference)