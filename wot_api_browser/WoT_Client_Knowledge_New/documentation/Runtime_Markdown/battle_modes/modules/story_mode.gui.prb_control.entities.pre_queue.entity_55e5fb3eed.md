# story_mode.gui.prb_control.entities.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.prb_control.entities.pre_queue.entity
- **Objects:** 198
- **Updated:** 2026-12-02 11:22:59

## Objects

### story_mode.gui.prb_control.entities.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/prb_control/entities/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "DequeueCtx", 
    "FUNCTIONAL_FLAG", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IStoryModeController", 
    "LOG_DEBUG", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "REQUEST_TYPE", 
    "SelectResult", 
    "StoryModeActionsValidator", 
    "StoryModeEntity", 
    "StoryModeEntryPoint", 
    "StoryModePermissions", 
    "StoryModeQueueCtx", 
    "Waiting", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "getOpenedPrebattleView", 
    "prbDispatcherProperty", 
    "showQueueWindow", 
    "storage_getter", 
    "tasksAvailableCheck", 
    "waitForLobby", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STORY_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader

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

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader"
}

**Additional Topics:** User Interface, BigWorld Engine, Crew and Skills, Entities and Components

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Clans and Team Play, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController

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

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, BigWorld Engine

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Sound and Audio, BigWorld Engine, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, BigWorld Engine

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, Sound and Audio, BigWorld Engine, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STORY_MODE", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_accountComponent", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_guiCtx", 
    "_loadHangar", 
    "_makeQueueCtxByAction", 
    "_skippedShowGUI", 
    "_validateParentControl", 
    "canDoActionWithoutVehicle", 
    "doAction", 
    "doSelectAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getPermissions", 
    "init", 
    "lobbyContext", 
    "onEnqueued", 
    "prbDispatcher", 
    "queue", 
    "storage", 
    "storyModeCtrl", 
    "uiLoader"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._accountComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** Entities and Components, User Interface, BigWorld Engine, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._guiCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._loadHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._skippedShowGUI

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.canDoActionWithoutVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.prb_control.entities.pre_queue.entity.Waiting"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.prb_control.entities.pre_queue.entity.getOpenedPrebattleView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, BigWorld Engine, Entities and Components

### story_mode.gui.prb_control.entities.pre_queue.entity.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.showQueueWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isSkipButtonVisible=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.tasksAvailableCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.waitForLobby

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.prb_control.entities.pre_queue.entity.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.gui.prb_control.entities.pre_queue.entity.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- story_mode.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- story_mode.gui.prb_control.entities.pre_queue.entity.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeActionsValidator - **INHERITS** -> gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.cancelCallback (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isOpened (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.rollback (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.show (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isResumeLocked (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.snapshort (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.close (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.hide (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getSuspendedWaiting (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.resume (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isSuspended (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.isVisible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.suspend (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaiting (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting.getWaitingView (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.Waiting - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.Waiting._Waiting__getWaiting (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.DequeueCtx.getRequestType (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._goToQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.prbDispatcher (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doSelectAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.fini (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._loadHangar (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._accountComponent (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._skippedShowGUI (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._doDequeue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._createActionsValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._validateParentControl (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._exitFromQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.exitFromQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getConfirmDialogMeta (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.queue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.doAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.init (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.getPermissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity.onEnqueued (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._makeQueueCtxByAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModeEntity._guiCtx (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.StoryModePermissions.canCreateSquad (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue.entity.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.prb_control.entities.pre_queue.entity.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)