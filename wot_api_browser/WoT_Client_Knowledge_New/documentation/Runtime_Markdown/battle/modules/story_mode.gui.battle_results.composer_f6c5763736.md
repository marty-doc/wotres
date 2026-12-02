# story_mode.gui.battle_results.composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_results.composer
- **Objects:** 103
- **Updated:** 2026-12-02 11:22:53

## Objects

### story_mode.gui.battle_results.composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_results/composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "IBattleResultStatsCtrl", 
    "ILobbyContext", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "PLAYER_TEAM_RESULT", 
    "STORY_MODE_RESULTS_BLOCK", 
    "StoryModeStatsComposer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getLogger", 
    "partial", 
    "showBattleResultWindow", 
    "showEpilogueWindow", 
    "showOnboardingBattleResultWindow", 
    "showOutroVideo", 
    "showPrebattleAndGoToQueue"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_results.composer.IStoryModeController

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.battle_results.composer.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.gui.battle_results.composer.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_results.composer.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_results.composer.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_results.composer.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.battle_results.composer.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.IStoryModeController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.battle_results.composer.PLAYER_TEAM_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.StoryModeStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_lobbyContext", 
    "_processOnboardingResults", 
    "_storyModeCtrl", 
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.StoryModeStatsComposer._processOnboardingResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resultVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.StoryModeStatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_results.composer.StoryModeStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer._logger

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.battle_results.composer.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### story_mode.gui.battle_results.composer.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.showBattleResultWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.battle_results.composer.showEpilogueWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.battle_results.composer.showOnboardingBattleResultWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.battle_results.composer.showOutroVideo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionId, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_results.composer.showPrebattleAndGoToQueue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- story_mode.gui.battle_results.composer.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.StoryModeStatsComposer.setResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.StoryModeStatsComposer.getVO (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.StoryModeStatsComposer.onShowResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.StoryModeStatsComposer.onResultsPosted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.StoryModeStatsComposer.clear (Runtime class dictionary)
- story_mode.gui.battle_results.composer.StoryModeStatsComposer - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.StoryModeStatsComposer._processOnboardingResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.battle_results.composer.PLAYER_TEAM_RESULT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.battle_results.composer.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getCredentials (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getRegionCode (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getServerSettings (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.isAccountComplete (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getPeripheryName (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.setCredentials (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.update (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.setServerSettings (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.setAccountComplete (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getBattlesCount (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.clear (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.getGuiCtx (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.ILobbyContext.collectUiStats (Runtime property descriptor)
- story_mode.gui.battle_results.composer.ILobbyContext - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- story_mode.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> story_mode.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- story_mode.gui.battle_results.composer - **IMPORTS** -> BigWorld (Runtime module namespace reference)