# story_mode.gui.app_loader.observers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.app_loader.observers
- **Objects:** 94
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.gui.app_loader.observers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/app_loader/observers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleLoadingObserver", 
    "BattlePageObserver", 
    "GameplayStateID", 
    "IAppLoader", 
    "IS_ONBOARDING_SEAMLESS_MISSION_CHANGING_ON", 
    "IStoryModeController", 
    "StoryModeBattlePageObserver", 
    "StoryModeObserverPredicate", 
    "StoryModeSwitchToBattleObserver", 
    "StoryModeSwitchToLobbyObserver", 
    "SwitchToBattleObserver", 
    "SwitchToLobbyObserver", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "absolute_import", 
    "dependency", 
    "getStoryModeBattle", 
    "isInStoryModeBattle", 
    "preInit", 
    "registerBattleObserverOverrideHandler", 
    "registerObservers", 
    "typing"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.BattleLoadingObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleStateResetObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.BattleLoadingObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.BattleLoadingObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.BattlePageObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.BattlePageObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.BattlePageObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.BattlePageObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.BattlePageObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.GameplayStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader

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

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Damage and Destruction

### story_mode.gui.app_loader.observers.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Damage and Destruction, Equipment and Consumables

### story_mode.gui.app_loader.observers.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IS_ONBOARDING_SEAMLESS_MISSION_CHANGING_ON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.IStoryModeController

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

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Crew and Skills

### story_mode.gui.app_loader.observers.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Client-Server Communication, Crew and Skills

### story_mode.gui.app_loader.observers.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, Crew and Skills, Entities and Components

### story_mode.gui.app_loader.observers.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.IStoryModeController"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.app_loader.observers.StoryModeBattlePageObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_storyModeCtrl", 
    "onExitState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattlePageObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.StoryModeBattlePageObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeBattlePageObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.StoryModeObserverPredicate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_storyModeCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createBattle", 
    "_destroyLobby", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.app_loader.observers.SwitchToBattleObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Damage and Destruction

### story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createLobby", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.app_loader.observers.SwitchToLobbyObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver._createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.SwitchToBattleObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createBattle", 
    "_destroyLobby", 
    "onEnterState"
  ], 
  "bases": [
    "gui.app_loader.observers.BattleStateResetObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.SwitchToBattleObserver._createBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToBattleObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.SwitchToBattleObserver._destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToBattleObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Damage and Destruction

### story_mode.gui.app_loader.observers.SwitchToBattleObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToBattleObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createLobby", 
    "_doCreate", 
    "_triggerID", 
    "getStateIDs", 
    "onStateChanged"
  ], 
  "bases": [
    "gui.app_loader.observers.AppLoaderObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver._createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToLobbyObserver"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver.getStateIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToLobbyObserver"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.SwitchToLobbyObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.SwitchToLobbyObserver"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.VIEW_ALIAS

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

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.app_loader.observers.VIEW_ALIAS"
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.getStoryModeBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.isInStoryModeBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Crew and Skills, Equipment and Consumables

### story_mode.gui.app_loader.observers.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

### story_mode.gui.app_loader.observers.registerBattleObserverOverrideHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Battle Logic, Client-Server Communication, Crew and Skills

### story_mode.gui.app_loader.observers.registerObservers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (proxy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Events and Handlers

## Relationships

- story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver - **INHERITS** -> gui.app_loader.observers.SwitchToLobbyObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.StoryModeSwitchToLobbyObserver._createLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.app_loader.observers.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver - **INHERITS** -> gui.app_loader.observers.BattleStateResetObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.SwitchToBattleObserver._createBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.SwitchToBattleObserver._destroyLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToBattleObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.SwitchToBattleObserver.onEnterState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.app_loader.observers.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.app_loader.observers.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.app_loader.observers.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver - **INHERITS** -> gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.SwitchToLobbyObserver.onStateChanged (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.SwitchToLobbyObserver.getStateIDs (Runtime class dictionary)
- story_mode.gui.app_loader.observers.SwitchToLobbyObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.SwitchToLobbyObserver._createLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.BattlePageObserver - **INHERITS** -> gui.app_loader.observers.AppLoaderObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.BattlePageObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.BattlePageObserver.onExitState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.BattlePageObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.BattlePageObserver.onEnterState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeObserverPredicate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeBattlePageObserver - **INHERITS** -> gui.app_loader.observers.BattlePageObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeBattlePageObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.StoryModeBattlePageObserver.onExitState (Runtime class dictionary)
- story_mode.gui.app_loader.observers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.app_loader.observers.BattleLoadingObserver - **INHERITS** -> gui.app_loader.observers.BattleStateResetObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.BattleLoadingObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.BattleLoadingObserver.onEnterState (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.app_loader.observers.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver - **INHERITS** -> gui.app_loader.observers.SwitchToBattleObserver (Runtime class __bases__)
- story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._createBattle (Runtime class dictionary)
- story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver - **DECLARES_METHOD** -> story_mode.gui.app_loader.observers.StoryModeSwitchToBattleObserver._destroyLobby (Runtime class dictionary)
- story_mode.gui.app_loader.observers.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)