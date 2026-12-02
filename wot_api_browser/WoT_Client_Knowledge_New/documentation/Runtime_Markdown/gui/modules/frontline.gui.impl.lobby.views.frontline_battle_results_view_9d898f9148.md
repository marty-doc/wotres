# frontline.gui.impl.lobby.views.frontline_battle_results_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.lobby.views.frontline_battle_results_view
- **Objects:** 122
- **Updated:** 2026-12-02 10:59:15

## Objects

### frontline.gui.impl.lobby.views.frontline_battle_results_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/views/frontline_battle_results_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "FrontlineBattleResultsSubPresenter", 
    "FrontlineBattleResultsView", 
    "FrontlineHangarAliases", 
    "FrontlinePostBattleResultsWindow", 
    "IBattleResultsService", 
    "IConnectionManager", 
    "IRoutableView", 
    "PostBattleResultsViewModel", 
    "R", 
    "SubstateRouter", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FrontlineBattleResultsView__battleResults", 
    "_FrontlineBattleResultsView__connectionMgr", 
    "_FrontlineBattleResultsView__localStorage", 
    "_FrontlineBattleResultsView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "arenaUniqueID", 
    "createContextMenu", 
    "createToolTipContent", 
    "getLocalStorage", 
    "getRouterModel", 
    "saveLocalStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._FrontlineBattleResultsView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.arenaUniqueID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.saveLocalStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineHangarAliases

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FRONTLINE_BATTLE_RESULTS", 
    "FRONTLINE_LOBBY_HANGAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage

### frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlinePostBattleResultsWindow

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Networking and Protocols

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView.getRouterModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.battleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.financialReport

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievementsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getBattleInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getFinancialReportType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getRouterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getTeamStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.router

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setDetailedPersonalEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.teamStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.R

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fini", 
    "init", 
    "isObservingState", 
    "onEnterState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewKey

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowFlags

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl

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

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl"
}

### frontline.gui.impl.lobby.views.frontline_battle_results_view.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.onEnterState (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.isObservingState (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.SubstateRouter.init (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewFlags.getViewType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineHangarAliases - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **INHERITS** -> gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getLocalStorage (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.viewModel (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.saveLocalStorage (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.arenaUniqueID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsView._FrontlineBattleResultsView__onClose (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IRoutableView.getRouterModel (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.center (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.area (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.move (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlineBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOver (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._onLoading (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTip (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.layoutID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.clear (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.flags (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.proxy (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewSettings.model (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.FrontlinePostBattleResultsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.teamStats (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.battleInfo (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.setAchievements (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.getRouterType (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.router (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.views.frontline_battle_results_view.PostBattleResultsViewModel.financialReport (Runtime property descriptor)
- frontline.gui.impl.lobby.views.frontline_battle_results_view.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)