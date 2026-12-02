# gui.impl.lobby.battle_results.random_battle_results_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.battle_results.random_battle_results_view
- **Objects:** 231
- **Updated:** 2026-12-02 11:10:53

## Objects

### gui.impl.lobby.battle_results.random_battle_results_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsEnv", 
    "DailyTabs", 
    "FlagWindow", 
    "IBattleResultsService", 
    "IBlurController", 
    "IConnectionManager", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IRoutableView", 
    "ImmediateSceneBlurConfig", 
    "PostBattleResultsWindow", 
    "R", 
    "RANDOM_BATTLE_RESULTS_SOUND_SPACE", 
    "RandomBattleResultsSubPresenter", 
    "RandomBattleResultsView", 
    "RandomBattleResultsViewModel", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "dependency", 
    "getLobbyStateMachine", 
    "getProgressionCategoriesPresenters", 
    "logging", 
    "partial", 
    "showDailyQuests", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleAchievementsSubPresenter__setAchievementsResults", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._clearMusicEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._onMusicFinished

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.DailyTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.FlagWindow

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

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBlurController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.createBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBlurController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.getSettingsByAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBlurController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, Vehicle Customization

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Store and Purchases

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Vehicles, Battle Logic, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Camera and View, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig.BLUR_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_results.random_battle_results_view.PostBattleResultsWindow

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

### gui.impl.lobby.battle_results.random_battle_results_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.battle_results.random_battle_results_view.RANDOM_BATTLE_RESULTS_SOUND_SPACE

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

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_POST_BATTLE_BLUR_SETTINGS_KEY", 
    "_RandomBattleResultsView__battleResults", 
    "_RandomBattleResultsView__blurCtrl", 
    "_RandomBattleResultsView__c11nService", 
    "_RandomBattleResultsView__connectionMgr", 
    "_RandomBattleResultsView__createFlagWindow", 
    "_RandomBattleResultsView__hangarSpace", 
    "_RandomBattleResultsView__localStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onOpenMissions", 
    "arenaUniqueID", 
    "blur", 
    "createContextMenu", 
    "createToolTipContent", 
    "getLocalStorage", 
    "getRouterModel", 
    "saveLocalStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._RandomBattleResultsView__createFlagWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onOpenMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.blur

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.saveLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getPlayerSatisfactionType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.additionalBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.baseCaptureInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAdditionalBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBaseCaptureInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPluginsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPlayerSatisfactionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.playerSatisfaction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setPathToPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.battle_results.random_battle_results_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.getProgressionCategoriesPresenters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### gui.impl.lobby.battle_results.random_battle_results_view.partial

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.lobby.battle_results.random_battle_results_view.showDailyQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subTab=, questId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.impl.lobby.battle_results.random_battle_results_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onClose (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.saveLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._RandomBattleResultsView__createFlagWindow (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onOpenMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.blur (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.FlagWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_battle_results_view.PostBattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBlurController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IBlurController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.createBlur (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBlurController - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig.BLUR_CLS (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_battle_results_view.DailyTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.teamStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.battleInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.financialReport (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel - **DECLARES_METHOD** -> gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)