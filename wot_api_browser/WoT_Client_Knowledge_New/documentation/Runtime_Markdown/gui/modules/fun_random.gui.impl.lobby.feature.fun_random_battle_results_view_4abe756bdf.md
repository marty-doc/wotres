# fun_random.gui.impl.lobby.feature.fun_random_battle_results_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.feature.fun_random_battle_results_view
- **Objects:** 95
- **Updated:** 2026-12-02 10:59:38

## Objects

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FUN_BATTLE_RESULTS_SOUND_SPACE", 
    "FunPostBattleResultsWindow", 
    "FunRandomBattleResultsEnv", 
    "FunRandomBattleResultsView", 
    "IBattleResultsService", 
    "IConnectionManager", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "collectBattleResultsSoundEnv", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FUN_BATTLE_RESULTS_SOUND_SPACE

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunPostBattleResultsWindow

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLastWinStatus"
  ], 
  "bases": [
    "gui.sounds.ambients.BattleResultsEnv"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv._getLastWinStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_FunRandomBattleResultsView__battleResults", 
    "_FunRandomBattleResultsView__connectionMgr", 
    "_FunRandomBattleResultsView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "arenaUniqueID", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "getDynamicSoundEnv", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._FunRandomBattleResultsView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.getDynamicSoundEnv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowFlags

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.collectBattleResultsSoundEnv

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaGuiType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables

## Relationships

- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.getDynamicSoundEnv (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.arenaUniqueID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._FunRandomBattleResultsView__onClose (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv - **INHERITS** -> gui.sounds.ambients.BattleResultsEnv (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunPostBattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.center (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.area (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.move (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.layoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.flags (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.proxy (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.model (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOver (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)