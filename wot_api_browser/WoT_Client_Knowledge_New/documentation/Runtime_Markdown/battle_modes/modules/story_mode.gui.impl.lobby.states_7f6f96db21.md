# story_mode.gui.impl.lobby.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.impl.lobby.states
- **Objects:** 111
- **Updated:** 2026-12-02 11:22:58

## Objects

### story_mode.gui.impl.lobby.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "GuiImplViewLobbyState", 
    "HijackTransition", 
    "IStoryModeController", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MissionSelectionView", 
    "PostBattleResultsStateMixin", 
    "R", 
    "ScopeTemplates", 
    "StateFlags", 
    "StoryModeBattleResultsState", 
    "StoryModeState", 
    "SubScopeSubLayerState", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "ViewLobbyState", 
    "_shallNavigateToStoryModeHangar", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.HijackTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.states.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.impl.lobby.states.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### story_mode.gui.impl.lobby.states.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### story_mode.gui.impl.lobby.states.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.states.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.states.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.lobby.states.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.IStoryModeController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.MissionSelectionView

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

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView.MODEL_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__getTaskState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onChangeTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onDossiersResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onMissionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onMissionsDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onTaskUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__openAbout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__readParallaxConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, model, isParallaxEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__selectMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, updateMissions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateMissionsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, currentTab)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateSelectedMission

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateSelectedMissionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, missionConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateTaskRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task, taskModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives, Progression and Economy

### story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, missionConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._onBackgroundLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._quit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView._setComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface

### story_mode.gui.impl.lobby.states.MissionSelectionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.MissionSelectionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.MissionSelectionView"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### story_mode.gui.impl.lobby.states.PostBattleResultsStateMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### story_mode.gui.impl.lobby.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.StoryModeBattleResultsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.StoryModeBattleResultsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.StoryModeBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.StoryModeBattleResultsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.StoryModeBattleResultsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.StoryModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.StoryModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.StoryModeState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.StoryModeState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.StoryModeState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.TopScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.TopScopeTopLayerState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.TransitionType._member_type_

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
  "owner_class": "story_mode.gui.impl.lobby.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.impl.lobby.states.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.VIEW_ALIAS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.VIEW_ALIAS"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.ViewKey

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

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.ViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.ViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.lobby.states.ViewLobbyState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### story_mode.gui.impl.lobby.states._shallNavigateToStoryModeHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### story_mode.gui.impl.lobby.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.impl.lobby.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.TopScopeTopLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.TopScopeTopLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.TopScopeTopLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- story_mode.gui.impl.lobby.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- story_mode.gui.impl.lobby.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- story_mode.gui.impl.lobby.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.impl.lobby.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.ViewLobbyState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.ViewLobbyState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.ViewLobbyState._onEntered (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.VIEW_ALIAS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.VIEW_ALIAS - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.VIEW_ALIAS._const_type (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.StoryModeState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.StoryModeState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.StoryModeState._PARENT_CLS (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.StoryModeState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.StoryModeState.getNavigationDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.lobby.states.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.StoryModeBattleResultsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.StoryModeBattleResultsState - **INHERITS** -> gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.StoryModeBattleResultsState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.StoryModeBattleResultsState._PARENT_CLS (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.StoryModeBattleResultsState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.StoryModeBattleResultsState.registerTransitions (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **INHERITS** -> story_mode.gui.impl.lobby.base_prb_view.BasePrbView (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateTaskRewards (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._onBackgroundLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__readParallaxConfig (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onViewStatusChanged (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._quit (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateSelectedMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView.createToolTip (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateSelectedMissionModel (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onSettingsUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView.createToolTipContent (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onTaskUnlocked (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onMissionSelect (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onDossiersResync (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateMissionsModels (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._finalize (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__openAbout (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._setComponents (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onMissionsDataUpdated (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._getEvents (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__selectMission (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__updateTasks (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._initialize (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__onChangeTab (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._onLoaded (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView._MissionSelectionView__getTaskState (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.MissionSelectionView - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.MissionSelectionView.MODEL_CLASS (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.TransitionType - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.TransitionType._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.lobby.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.lobby.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.SubScopeSubLayerState - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.HijackTransition.execute (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.HijackTransition - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.HijackTransition.getPriority (Runtime class dictionary)
- story_mode.gui.impl.lobby.states - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.lobby.states.PostBattleResultsStateMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.lobby.states.LobbyStateDescription - **DECLARES_METHOD** -> story_mode.gui.impl.lobby.states.LobbyStateDescription.Info (Runtime class dictionary)
- story_mode.gui.impl.lobby.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)