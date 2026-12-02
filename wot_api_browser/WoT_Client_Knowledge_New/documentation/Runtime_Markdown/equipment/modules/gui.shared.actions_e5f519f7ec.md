# gui.shared.actions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.actions
- **Objects:** 205
- **Updated:** 2026-12-02 11:16:23

## Objects

### gui.shared.actions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/actions/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "Action", 
    "ActionsChain", 
    "BigWorld", 
    "CONNECT_TO_PERIPHERY_DELAY", 
    "ConnectToPeriphery", 
    "DISCONNECT_FROM_PERIPHERY_DELAY", 
    "DisconnectFromPeriphery", 
    "EVENT_BUS_SCOPE", 
    "FUNCTIONAL_FLAG", 
    "GUICommonEvent", 
    "IAppLoader", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "ILobbyContext", 
    "ILoginManager", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LeavePrbEntity", 
    "LeavePrbModalEntity", 
    "LeaveWinbackModeEntity", 
    "LoginEvent", 
    "LoginEventEx", 
    "OnLobbyInitedAction", 
    "PrbInvitesInit", 
    "SelectPrb", 
    "WINBACK_BATTLE_TOKEN_DRAW_REASON", 
    "WaitFlagActivation", 
    "Waiting", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "chains", 
    "dependency", 
    "g_eventBus", 
    "g_preDefinedHosts", 
    "game_loading_bindings", 
    "getHostURL", 
    "leaveWinbackMode"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.Action

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "invoke", 
    "isCompleted", 
    "isInstantaneous", 
    "isRunning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.Action.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Action"
}

**Additional Topics:** User Interface

### gui.shared.actions.Action.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Action"
}

**Additional Topics:** User Interface

### gui.shared.actions.Action.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Action"
}

**Additional Topics:** User Interface

### gui.shared.actions.Action.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Action"
}

**Additional Topics:** User Interface

### gui.shared.actions.ActionsChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActionsChain__goToNextAction", 
    "_ActionsChain__tick", 
    "_ActionsChain__timeLoop", 
    "isActive", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.ActionsChain._ActionsChain__goToNextAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.ActionsChain._ActionsChain__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ActionsChain"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.actions.ActionsChain._ActionsChain__timeLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.ActionsChain.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.ActionsChain.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.ActionsChain.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ActionsChain"
}

**Additional Topics:** User Interface

### gui.shared.actions.CONNECT_TO_PERIPHERY_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.actions.ConnectToPeriphery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConnectToPeriphery__addHandlers", 
    "_ConnectToPeriphery__connectionFailed", 
    "_ConnectToPeriphery__doConnect", 
    "_ConnectToPeriphery__onConnected", 
    "_ConnectToPeriphery__onLoginQueueClosed", 
    "_ConnectToPeriphery__onRejected", 
    "_ConnectToPeriphery__removeHandlers", 
    "connectionMgr", 
    "invoke", 
    "isInstantaneous", 
    "isRunning", 
    "lobbyContext", 
    "loginManager"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__addHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__connectionFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__doConnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__onLoginQueueClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__onRejected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__removeHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.ConnectToPeriphery.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.ConnectToPeriphery.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.ConnectToPeriphery.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ConnectToPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.DISCONNECT_FROM_PERIPHERY_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.actions.DisconnectFromPeriphery

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "appLoader", 
    "connectionMgr", 
    "gameplay", 
    "invoke", 
    "isInstantaneous", 
    "isRunning", 
    "loginManager"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.DisconnectFromPeriphery.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.DisconnectFromPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.DisconnectFromPeriphery.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.DisconnectFromPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.DisconnectFromPeriphery.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.DisconnectFromPeriphery"
}

**Additional Topics:** User Interface

### gui.shared.actions.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.GUICommonEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LOBBY_VIEW_LOADED", 
    "LOBBY_VIEW_LOADING"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.IAppLoader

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

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### gui.shared.actions.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface

### gui.shared.actions.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.actions.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.shared.actions.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface

### gui.shared.actions.IConnectionManager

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

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.shared.actions.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.shared.actions.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.actions.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.actions.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.actions.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface

### gui.shared.actions.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.IGameplayLogic"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.actions.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.actions.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.shared.actions.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.actions.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.actions.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.shared.actions.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.actions.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.actions.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.ILoginManager"
}

**Additional Topics:** User Interface

### gui.shared.actions.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.actions.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.actions.LeavePrbEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LeavePrbEntity__doLeave", 
    "invoke", 
    "isInstantaneous"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbEntity._LeavePrbEntity__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeavePrbEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbEntity.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeavePrbEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbEntity.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeavePrbEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbModalEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LeavePrbModalEntity__doLeave", 
    "invoke", 
    "isInstantaneous"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbModalEntity._LeavePrbModalEntity__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeavePrbModalEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbModalEntity.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeavePrbModalEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeavePrbModalEntity.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeavePrbModalEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeaveWinbackModeEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_LeaveWinbackModeEntity__doLeave", 
    "invoke", 
    "isInstantaneous"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeaveWinbackModeEntity._LeaveWinbackModeEntity__doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeaveWinbackModeEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeaveWinbackModeEntity.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeaveWinbackModeEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LeaveWinbackModeEntity.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.LeaveWinbackModeEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.shared.actions.LoginEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CANCEL_LGN_QUEUE", 
    "CONNECTION_FAILED", 
    "DISCONNECTION_STARTED", 
    "LOGIN_VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.LoginEventEx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ON_LOGIN_QUEUE_CLOSED", 
    "SWITCH_LOGIN_QUEUE_TO_AUTO"
  ], 
  "bases": [
    "gui.shared.events.LoginEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.actions.OnLobbyInitedAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_OnLobbyInitedAction__onLobbyInited", 
    "invoke"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.OnLobbyInitedAction._OnLobbyInitedAction__onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.OnLobbyInitedAction"
}

**Additional Topics:** User Interface

### gui.shared.actions.OnLobbyInitedAction.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.OnLobbyInitedAction"
}

**Additional Topics:** User Interface

### gui.shared.actions.PrbInvitesInit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_PrbInvitesInit__onInvitesListInited", 
    "invoke", 
    "isInstantaneous"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.actions.PrbInvitesInit._PrbInvitesInit__onInvitesListInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.PrbInvitesInit"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.actions.PrbInvitesInit.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.PrbInvitesInit"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.actions.PrbInvitesInit.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.PrbInvitesInit"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.shared.actions.SelectPrb

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SelectPrb__doSelect", 
    "invoke", 
    "isInstantaneous"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.SelectPrb._SelectPrb__doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.SelectPrb"
}

**Additional Topics:** User Interface

### gui.shared.actions.SelectPrb.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.SelectPrb"
}

**Additional Topics:** User Interface

### gui.shared.actions.SelectPrb.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.SelectPrb"
}

**Additional Topics:** User Interface

### gui.shared.actions.WINBACK_BATTLE_TOKEN_DRAW_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "MANUAL", 
    "REGULAR", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.actions.WINBACK_BATTLE_TOKEN_DRAW_REASON._member_type_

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
  "owner_class": "gui.shared.actions.WINBACK_BATTLE_TOKEN_DRAW_REASON"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.shared.actions.WaitFlagActivation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "inactivate", 
    "invoke", 
    "isInstantaneous", 
    "isRunning"
  ], 
  "bases": [
    "gui.shared.actions.Action"
  ]
}

**Additional Topics:** User Interface

### gui.shared.actions.WaitFlagActivation.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.WaitFlagActivation"
}

**Additional Topics:** User Interface

### gui.shared.actions.WaitFlagActivation.inactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.WaitFlagActivation"
}

**Additional Topics:** User Interface

### gui.shared.actions.WaitFlagActivation.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.WaitFlagActivation"
}

**Additional Topics:** User Interface

### gui.shared.actions.WaitFlagActivation.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.WaitFlagActivation"
}

**Additional Topics:** User Interface

### gui.shared.actions.WaitFlagActivation.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.WaitFlagActivation"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting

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

**Additional Topics:** User Interface

### gui.shared.actions.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.actions.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.actions.Waiting"
}

**Additional Topics:** User Interface

### gui.shared.actions.WindowLayer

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

**Additional Topics:** User Interface

### gui.shared.actions.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.actions.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** User Interface

### gui.shared.actions.getHostURL

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.actions.leaveWinbackMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

## Relationships

- gui.shared.actions.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.writePreferences (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_PROPERTY** -> gui.shared.actions.ILoginManager.servers (Runtime property descriptor)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.fini (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_PROPERTY** -> gui.shared.actions.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_PROPERTY** -> gui.shared.actions.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.init (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.stopWgc (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.getPreference (Runtime class dictionary)
- gui.shared.actions.ILoginManager - **DECLARES_METHOD** -> gui.shared.actions.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.shared.actions.OnLobbyInitedAction - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.OnLobbyInitedAction - **DECLARES_METHOD** -> gui.shared.actions.OnLobbyInitedAction.invoke (Runtime class dictionary)
- gui.shared.actions.OnLobbyInitedAction - **DECLARES_METHOD** -> gui.shared.actions.OnLobbyInitedAction._OnLobbyInitedAction__onLobbyInited (Runtime class dictionary)
- gui.shared.actions - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.actions.SelectPrb - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.SelectPrb - **DECLARES_METHOD** -> gui.shared.actions.SelectPrb.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.SelectPrb - **DECLARES_METHOD** -> gui.shared.actions.SelectPrb.invoke (Runtime class dictionary)
- gui.shared.actions.SelectPrb - **DECLARES_METHOD** -> gui.shared.actions.SelectPrb._SelectPrb__doSelect (Runtime class dictionary)
- gui.shared.actions.LeaveWinbackModeEntity - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.LeaveWinbackModeEntity - **DECLARES_METHOD** -> gui.shared.actions.LeaveWinbackModeEntity.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.LeaveWinbackModeEntity - **DECLARES_METHOD** -> gui.shared.actions.LeaveWinbackModeEntity.invoke (Runtime class dictionary)
- gui.shared.actions.LeaveWinbackModeEntity - **DECLARES_METHOD** -> gui.shared.actions.LeaveWinbackModeEntity._LeaveWinbackModeEntity__doLeave (Runtime class dictionary)
- gui.shared.actions.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.isOpened (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.rollback (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.show (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.snapshort (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.close (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.hide (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.resume (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.isVisible (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.suspend (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.actions.Waiting - **DECLARES_METHOD** -> gui.shared.actions.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__connectionFailed (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery.isRunning (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery.invoke (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__onRejected (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__onConnected (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__removeHandlers (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__onLoginQueueClosed (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__addHandlers (Runtime class dictionary)
- gui.shared.actions.ConnectToPeriphery - **DECLARES_METHOD** -> gui.shared.actions.ConnectToPeriphery._ConnectToPeriphery__doConnect (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.fini (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.init (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.actions.IAppLoader - **DECLARES_METHOD** -> gui.shared.actions.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.actions.Action - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.Action - **DECLARES_METHOD** -> gui.shared.actions.Action.isCompleted (Runtime class dictionary)
- gui.shared.actions.Action - **DECLARES_METHOD** -> gui.shared.actions.Action.isRunning (Runtime class dictionary)
- gui.shared.actions.Action - **DECLARES_METHOD** -> gui.shared.actions.Action.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.Action - **DECLARES_METHOD** -> gui.shared.actions.Action.invoke (Runtime class dictionary)
- gui.shared.actions.PrbInvitesInit - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.PrbInvitesInit - **DECLARES_METHOD** -> gui.shared.actions.PrbInvitesInit.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.PrbInvitesInit - **DECLARES_METHOD** -> gui.shared.actions.PrbInvitesInit.invoke (Runtime class dictionary)
- gui.shared.actions.PrbInvitesInit - **DECLARES_METHOD** -> gui.shared.actions.PrbInvitesInit._PrbInvitesInit__onInvitesListInited (Runtime class dictionary)
- gui.shared.actions.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.shared.actions.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.isConnected (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.areaID (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.loginName (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.disconnect (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.url (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.databaseID (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.shared.actions.IConnectionManager - **DECLARES_PROPERTY** -> gui.shared.actions.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.shared.actions.IConnectionManager - **DECLARES_METHOD** -> gui.shared.actions.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.shared.actions.DisconnectFromPeriphery - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.DisconnectFromPeriphery - **DECLARES_METHOD** -> gui.shared.actions.DisconnectFromPeriphery.isRunning (Runtime class dictionary)
- gui.shared.actions.DisconnectFromPeriphery - **DECLARES_METHOD** -> gui.shared.actions.DisconnectFromPeriphery.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.DisconnectFromPeriphery - **DECLARES_METHOD** -> gui.shared.actions.DisconnectFromPeriphery.invoke (Runtime class dictionary)
- gui.shared.actions.WaitFlagActivation - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.WaitFlagActivation - **DECLARES_METHOD** -> gui.shared.actions.WaitFlagActivation.activate (Runtime class dictionary)
- gui.shared.actions.WaitFlagActivation - **DECLARES_METHOD** -> gui.shared.actions.WaitFlagActivation.isRunning (Runtime class dictionary)
- gui.shared.actions.WaitFlagActivation - **DECLARES_METHOD** -> gui.shared.actions.WaitFlagActivation.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.WaitFlagActivation - **DECLARES_METHOD** -> gui.shared.actions.WaitFlagActivation.invoke (Runtime class dictionary)
- gui.shared.actions.WaitFlagActivation - **DECLARES_METHOD** -> gui.shared.actions.WaitFlagActivation.inactivate (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.stop (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.tick (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.start (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.shared.actions.IGameplayLogic - **DECLARES_METHOD** -> gui.shared.actions.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.shared.actions - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.shared.actions.WINBACK_BATTLE_TOKEN_DRAW_REASON - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.shared.actions.WINBACK_BATTLE_TOKEN_DRAW_REASON - **DECLARES_METHOD** -> gui.shared.actions.WINBACK_BATTLE_TOKEN_DRAW_REASON._member_type_ (Runtime class dictionary)
- gui.shared.actions.LeavePrbModalEntity - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.LeavePrbModalEntity - **DECLARES_METHOD** -> gui.shared.actions.LeavePrbModalEntity.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.LeavePrbModalEntity - **DECLARES_METHOD** -> gui.shared.actions.LeavePrbModalEntity.invoke (Runtime class dictionary)
- gui.shared.actions.LeavePrbModalEntity - **DECLARES_METHOD** -> gui.shared.actions.LeavePrbModalEntity._LeavePrbModalEntity__doLeave (Runtime class dictionary)
- gui.shared.actions.LoginEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.actions.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.actions - **IMPORTS** -> gui.shared.actions.chains (Runtime module namespace reference)
- gui.shared.actions.GUICommonEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.actions - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.actions.LoginEventEx - **INHERITS** -> gui.shared.events.LoginEvent (Runtime class __bases__)
- gui.shared.actions.LeavePrbEntity - **INHERITS** -> gui.shared.actions.Action (Runtime class __bases__)
- gui.shared.actions.LeavePrbEntity - **DECLARES_METHOD** -> gui.shared.actions.LeavePrbEntity.isInstantaneous (Runtime class dictionary)
- gui.shared.actions.LeavePrbEntity - **DECLARES_METHOD** -> gui.shared.actions.LeavePrbEntity.invoke (Runtime class dictionary)
- gui.shared.actions.LeavePrbEntity - **DECLARES_METHOD** -> gui.shared.actions.LeavePrbEntity._LeavePrbEntity__doLeave (Runtime class dictionary)
- gui.shared.actions - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.shared.actions.ActionsChain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.ActionsChain.stop (Runtime class dictionary)
- gui.shared.actions.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.ActionsChain._ActionsChain__timeLoop (Runtime class dictionary)
- gui.shared.actions.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.ActionsChain.start (Runtime class dictionary)
- gui.shared.actions.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.ActionsChain._ActionsChain__goToNextAction (Runtime class dictionary)
- gui.shared.actions.ActionsChain - **DECLARES_METHOD** -> gui.shared.actions.ActionsChain._ActionsChain__tick (Runtime class dictionary)
- gui.shared.actions.ActionsChain - **DECLARES_PROPERTY** -> gui.shared.actions.ActionsChain.isActive (Runtime property descriptor)
- gui.shared.actions.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.actions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.update (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.actions.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.actions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.actions.ILobbyContext - **DECLARES_METHOD** -> gui.shared.actions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)