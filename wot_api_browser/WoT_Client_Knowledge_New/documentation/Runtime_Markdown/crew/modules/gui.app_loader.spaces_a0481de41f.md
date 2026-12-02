# gui.app_loader.spaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.app_loader.spaces
- **Objects:** 242
- **Updated:** 2026-12-02 11:03:50

## Objects

### gui.app_loader.spaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/app_loader/spaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_KICK_REASONS", 
    "APP_NAME_SPACE", 
    "ARENA_GUI_TYPE", 
    "ApplicationStateID", 
    "BattleLoadingSpace", 
    "BattleReplay", 
    "BattleSpace", 
    "BigWorld", 
    "CloseGameLoadingMixin", 
    "CloseWindowEvent", 
    "DialogsInterface", 
    "DisconnectDialogAction", 
    "DisconnectReason", 
    "EVENT_BUS_SCOPE", 
    "GameLoadingStates", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "IGlobalSpace", 
    "IHangarSpace", 
    "ILobbyContext", 
    "ILoginManager", 
    "IReloginController", 
    "LobbySimpleEvent", 
    "LobbySpace", 
    "LoginEvent", 
    "LoginSpace", 
    "R", 
    "ReplayBattleSpace", 
    "ReplayFinishDialogAction", 
    "ReplayLoadingSpace", 
    "ReplayVersionDiffersDialogAction", 
    "ReprInjector", 
    "ShowDialogAction", 
    "ViewEventType", 
    "Waiting", 
    "WaitingSpace", 
    "_ArenaSpace", 
    "_REASON", 
    "_SPACE_ID", 
    "_acceptVersionDiffering", 
    "_disableTimeWarpInReplay", 
    "_onReplayBattleLoadingFinished", 
    "_stopBattleReplay", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "gameLoading", 
    "isPlayerAvatar"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ACCOUNT_KICK_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "BAN", 
    "BAN_RANGE", 
    "CLIENT_INACTIVE", 
    "CURFEW_BAN", 
    "DEMO_ACCOUNT_BOOTCAMP_FAILURE", 
    "DOSSIERS_UNAVAILABLE", 
    "LOGIN_TO_OTHER_GAME", 
    "NO_CONNECTION", 
    "PRIVATE_CHANNEL_IS_DISABLED", 
    "PRIVATE_CHANNEL_NAME_PROTECTION", 
    "SERVER_SHUT_DOWN", 
    "SESSION_TRACKER_KICK", 
    "SPAM_PROTECTION_DOSSIER", 
    "SPAM_PROTECTION_PDATA", 
    "SPAM_PROTECTION_SHOP", 
    "STEAM_LOGIN_NOT_ALLOWED", 
    "SYSTEM_FAILURE", 
    "UNAVAILABLE_PERIPHERY", 
    "UNKNOWN", 
    "VERSION_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.APP_NAME_SPACE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.ApplicationStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "NOT_CREATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleLoadingSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_closeGameLoading", 
    "getSpaceID", 
    "hideGUI", 
    "showGUI", 
    "updateGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.CloseGameLoadingMixin", 
    "gui.app_loader.spaces._ArenaSpace"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleLoadingSpace._closeGameLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleLoadingSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleLoadingSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleLoadingSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleLoadingSpace.updateGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getSpaceID", 
    "showGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces._ArenaSpace"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleSpace"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces.BattleSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.BattleSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CloseGameLoadingMixin__cancelCallback", 
    "_CloseGameLoadingMixin__delayedWaitingHiddenHandler", 
    "_CloseGameLoadingMixin__waitingHiddenHandler", 
    "_closeGameLoading", 
    "_unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__delayedWaitingHiddenHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Timers and Scheduling

### gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__waitingHiddenHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin._closeGameLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.CloseGameLoadingMixin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.CloseWindowEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BUY_VEHICLE_VIEW_CLOSED", 
    "ELITE_WINDOW_CLOSED", 
    "EULA_CLOSED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.app_loader.spaces.DisconnectDialogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DisconnectDialogAction__expiryTime", 
    "_DisconnectDialogAction__kickReasonType", 
    "_DisconnectDialogAction__reason", 
    "doAction"
  ], 
  "bases": [
    "gui.app_loader.spaces.ShowDialogAction"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.spaces.DisconnectDialogAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.DisconnectDialogAction"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.spaces.DisconnectReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.GameLoadingStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.GameLoadingStates"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols

### gui.app_loader.spaces.IGameplayLogic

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.app_loader.spaces.IGlobalSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.setup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IGlobalSpace.updateGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.app_loader.spaces.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.app_loader.spaces.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.app_loader.spaces.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.app_loader.spaces.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.app_loader.spaces.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.app_loader.spaces.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.app_loader.spaces.ILoginManager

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Social Features and Communication

### gui.app_loader.spaces.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.app_loader.spaces.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.IReloginController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.app_loader.spaces.IReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.IReloginController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.app_loader.spaces.IReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IReloginController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.app_loader.spaces.LobbySimpleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.LobbySpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_disconnectStartHandler", 
    "fini", 
    "gameplay", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "showGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.CloseGameLoadingMixin", 
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LobbySpace._disconnectStartHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.LobbySpace.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LobbySpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces.LobbySpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LobbySpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LobbySpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.LoginSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_LoginSpace__isReconnectActive", 
    "_action", 
    "_clearEntitiesAndSpaces", 
    "_doActionIfNeed", 
    "_isPlayerLoadingActive", 
    "_loadViewHandler", 
    "_loginViewReadyHandler", 
    "_onDisconnected", 
    "_onEULAClosed", 
    "_onLoginFailed", 
    "_onTryToLogin", 
    "connectionMgr", 
    "fini", 
    "getSpaceID", 
    "hangarSpace", 
    "hideGUI", 
    "init", 
    "loginManager", 
    "reloginCtrl", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._LoginSpace__isReconnectActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._clearEntitiesAndSpaces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._doActionIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._loadViewHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.app_loader.spaces.LoginSpace._loginViewReadyHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.app_loader.spaces.LoginSpace._onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._onEULAClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._onLoginFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace._onTryToLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.setup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.LoginSpace.updateGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.R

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

### gui.app_loader.spaces.ReplayBattleSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hideGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.BattleSpace"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces.ReplayBattleSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReplayBattleSpace"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces.ReplayFinishDialogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction", 
    "getAppNS"
  ], 
  "bases": [
    "gui.app_loader.spaces.ShowDialogAction"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### gui.app_loader.spaces.ReplayFinishDialogAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReplayFinishDialogAction"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### gui.app_loader.spaces.ReplayFinishDialogAction.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReplayFinishDialogAction"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### gui.app_loader.spaces.ReplayLoadingSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "hideGUI", 
    "showGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.BattleLoadingSpace"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces.ReplayLoadingSpace.hideGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReplayLoadingSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces.ReplayLoadingSpace.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory, appNS, appState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReplayLoadingSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces.ReplayVersionDiffersDialogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.app_loader.spaces.ShowDialogAction"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### gui.app_loader.spaces.ReplayVersionDiffersDialogAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReplayVersionDiffersDialogAction"
}

**Additional Topics:** User Interface, Equipment and Consumables, Replays and Battle Recording

### gui.app_loader.spaces.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.ShowDialogAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getAppNS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.spaces.ShowDialogAction.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ShowDialogAction"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.spaces.ShowDialogAction.getAppNS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.ShowDialogAction"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.spaces.ViewEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.app_loader.spaces.Waiting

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.app_loader.spaces.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.WaitingSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getSpaceID"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces.WaitingSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.app_loader.spaces.WaitingSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### gui.app_loader.spaces._ArenaSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_arenaGuiType"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.app_loader.spaces._REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces._SPACE_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces._acceptVersionDiffering

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.app_loader.spaces._disableTimeWarpInReplay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces._onReplayBattleLoadingFinished

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces._stopBattleReplay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.app_loader.spaces.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.app_loader.spaces.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.app_loader.spaces.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.app_loader.spaces.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.writePreferences (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.ILoginManager.servers (Runtime property descriptor)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.fini (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.init (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.stopWgc (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.getPreference (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager - **DECLARES_METHOD** -> gui.app_loader.spaces.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **INHERITS** -> skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._loadViewHandler (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.update (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._onTryToLogin (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._onDisconnected (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.LoginSpace._LoginSpace__isReconnectActive (Runtime property descriptor)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._loginViewReadyHandler (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._onEULAClosed (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._clearEntitiesAndSpaces (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.fini (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.setup (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.init (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._onLoginFailed (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace._doActionIfNeed (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LoginSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.spaces.APP_NAME_SPACE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ViewEventType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.app_loader.spaces.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ReprInjector - **DECLARES_METHOD** -> gui.app_loader.spaces.ReprInjector.simple (Runtime class dictionary)
- gui.app_loader.spaces.ReprInjector - **DECLARES_METHOD** -> gui.app_loader.spaces.ReprInjector.withParent (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.setup (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.init (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.update (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.fini (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IGlobalSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.LobbySimpleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.app_loader.spaces.DisconnectReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.DisconnectDialogAction - **INHERITS** -> gui.app_loader.spaces.ShowDialogAction (Runtime class __bases__)
- gui.app_loader.spaces.DisconnectDialogAction - **DECLARES_METHOD** -> gui.app_loader.spaces.DisconnectDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.CloseWindowEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.app_loader.spaces.CloseGameLoadingMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__cancelCallback (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin._unsubscribe (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__delayedWaitingHiddenHandler (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin.fini (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin.init (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin._closeGameLoading (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin - **DECLARES_METHOD** -> gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__waitingHiddenHandler (Runtime class dictionary)
- gui.app_loader.spaces.LoginEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.app_loader.spaces._ArenaSpace - **INHERITS** -> skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.ReplayVersionDiffersDialogAction - **INHERITS** -> gui.app_loader.spaces.ShowDialogAction (Runtime class __bases__)
- gui.app_loader.spaces.ReplayVersionDiffersDialogAction - **DECLARES_METHOD** -> gui.app_loader.spaces.ReplayVersionDiffersDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.ReplayFinishDialogAction - **INHERITS** -> gui.app_loader.spaces.ShowDialogAction (Runtime class __bases__)
- gui.app_loader.spaces.ReplayFinishDialogAction - **DECLARES_METHOD** -> gui.app_loader.spaces.ReplayFinishDialogAction.getAppNS (Runtime class dictionary)
- gui.app_loader.spaces.ReplayFinishDialogAction - **DECLARES_METHOD** -> gui.app_loader.spaces.ReplayFinishDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces._SPACE_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.space (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.init (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.destroy (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.isPremium (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.spaceID (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.spacePath (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.inited (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.app_loader.spaces._REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.app_loader.spaces.ACCOUNT_KICK_REASONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.cancelCallback (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.isOpened (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.rollback (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.show (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.isResumeLocked (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.snapshort (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.close (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.hide (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.resume (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.isSuspended (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.isVisible (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.suspend (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.getWaiting (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting.getWaitingView (Runtime class dictionary)
- gui.app_loader.spaces.Waiting - **DECLARES_METHOD** -> gui.app_loader.spaces.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.app_loader.spaces.BattleSpace - **INHERITS** -> gui.app_loader.spaces._ArenaSpace (Runtime class __bases__)
- gui.app_loader.spaces.BattleSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.app_loader.spaces.WaitingSpace - **INHERITS** -> skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.WaitingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.WaitingSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.app_loader.spaces.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.app_loader.spaces.GameLoadingStates - **DECLARES_METHOD** -> gui.app_loader.spaces.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.app_loader.spaces.ReplayLoadingSpace - **INHERITS** -> gui.app_loader.spaces.BattleLoadingSpace (Runtime class __bases__)
- gui.app_loader.spaces.ReplayLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.ReplayLoadingSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.ReplayLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.ReplayLoadingSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace - **INHERITS** -> gui.app_loader.spaces.CloseGameLoadingMixin (Runtime class __bases__)
- gui.app_loader.spaces.BattleLoadingSpace - **INHERITS** -> gui.app_loader.spaces._ArenaSpace (Runtime class __bases__)
- gui.app_loader.spaces.BattleLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleLoadingSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleLoadingSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleLoadingSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleLoadingSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.BattleLoadingSpace._closeGameLoading (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.isConnected (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.areaID (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.loginName (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.disconnect (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.url (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.databaseID (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager - **DECLARES_METHOD** -> gui.app_loader.spaces.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.app_loader.spaces.ShowDialogAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ShowDialogAction - **DECLARES_METHOD** -> gui.app_loader.spaces.ShowDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.ShowDialogAction - **DECLARES_METHOD** -> gui.app_loader.spaces.ShowDialogAction.getAppNS (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.stop (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.tick (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.start (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic - **DECLARES_METHOD** -> gui.app_loader.spaces.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace - **INHERITS** -> gui.app_loader.spaces.CloseGameLoadingMixin (Runtime class __bases__)
- gui.app_loader.spaces.LobbySpace - **INHERITS** -> skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.LobbySpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LobbySpace.init (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LobbySpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LobbySpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LobbySpace.fini (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LobbySpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace - **DECLARES_METHOD** -> gui.app_loader.spaces.LobbySpace._disconnectStartHandler (Runtime class dictionary)
- gui.app_loader.spaces.ApplicationStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.app_loader.spaces.ReplayBattleSpace - **INHERITS** -> gui.app_loader.spaces.BattleSpace (Runtime class __bases__)
- gui.app_loader.spaces.ReplayBattleSpace - **DECLARES_METHOD** -> gui.app_loader.spaces.ReplayBattleSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.app_loader.spaces.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.app_loader.spaces.IReloginController - **DECLARES_METHOD** -> gui.app_loader.spaces.IReloginController.doRelogin (Runtime class dictionary)
- gui.app_loader.spaces.IReloginController - **DECLARES_PROPERTY** -> gui.app_loader.spaces.IReloginController.isActive (Runtime property descriptor)
- gui.app_loader.spaces - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.app_loader.spaces - **IMPORTS** -> gui.game_loading.loading (Runtime module namespace reference)
- gui.app_loader.spaces.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_PROPERTY** -> gui.app_loader.spaces.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.update (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.clear (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_PROPERTY** -> gui.app_loader.spaces.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.app_loader.spaces.ILobbyContext - **DECLARES_METHOD** -> gui.app_loader.spaces.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)