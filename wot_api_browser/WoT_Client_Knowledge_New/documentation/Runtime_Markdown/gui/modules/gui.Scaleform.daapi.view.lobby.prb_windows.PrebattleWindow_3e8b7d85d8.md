# gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow
- **Objects:** 168
- **Updated:** 2026-12-02 11:01:42

## Objects

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "DATA_TYPE", 
    "EVENT_BUS_SCOPE", 
    "FocusEvent", 
    "ICraftmachineController", 
    "ILegacyListener", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "LeavePrbAction", 
    "MESSENGER_VIEW_ALIAS", 
    "MODULE_NAME_SEPARATOR", 
    "MessengerEntry", 
    "MessengerStorageDescriptor", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_PLAYERS_SORT_TYPES", 
    "PROTO_TYPE", 
    "PrebattleWindow", 
    "PrebattleWindowMeta", 
    "SFViewLoadParams", 
    "SetPlayerStateCtx", 
    "TARGET_ID", 
    "USER_GUI_TYPE", 
    "UsersStorage", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "channel_num_gen", 
    "decodeRoster", 
    "dependency", 
    "events", 
    "g_currentVehicle", 
    "g_messengerEvents", 
    "g_settings", 
    "int2roman", 
    "messages", 
    "prb_items", 
    "proto_getter", 
    "stored_window"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.CTRL_ENTITY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.DATA_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.FocusEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ICraftmachineController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getModuleName"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ICraftmachineController.getModuleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ICraftmachineController"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MESSENGER_VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CHANNEL_COMPONENT", 
    "CHANNEL_MANAGEMENT_WINDOW", 
    "CONNECT_TO_SECURE_CHANNEL_WINDOW", 
    "FAQ_WINDOW", 
    "LAZY_CHANNEL_WINDOW", 
    "LOBBY_CHANNEL_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MODULE_NAME_SEPARATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

, 

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.POP_UP_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PREBATTLE_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PREBATTLE_PLAYERS_SORT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BY_PLAYER_NAME", 
    "BY_STATE", 
    "BY_VEHICLE", 
    "OBSERVERS_TO_BOTTOM", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_PrebattleWindow__craftmacineConrtoller", 
    "_PrebattleWindow__handlePrbChannelControllerInited", 
    "_closeSendInvitesWindow", 
    "_dispose", 
    "_doLeave", 
    "_handleCurrentVehicleChanged", 
    "_isInLegacyPreBattle", 
    "_makeAccountsData", 
    "_onRegisterFlashComponent", 
    "_onUserActionReceived", 
    "_populate", 
    "_setRosterList", 
    "bwProto", 
    "canSendInvite", 
    "chat", 
    "getClientID", 
    "isLeaveBtnEnabled", 
    "isPlayerCreator", 
    "isPlayerReady", 
    "isReadyBtnEnabled", 
    "lobbyContext", 
    "onFocusIn", 
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onSourceLoaded", 
    "onWindowClose", 
    "onWindowMinimize", 
    "requestToKickPlayer", 
    "requestToLeave", 
    "requestToReady", 
    "showFAQWindow", 
    "showPrebattleSendInvitesWindow", 
    "startListening", 
    "stopListening", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.PrebattleWindowMeta.PrebattleWindowMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._PrebattleWindow__handlePrbChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._closeSendInvitesWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._handleCurrentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._isInLegacyPreBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._makeAccountsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionIndex, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._setRosterList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.chat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isLeaveBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isPlayerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isReadyBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onSourceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.requestToKickPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.requestToLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.requestToReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.showPrebattleSendInvitesWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "as_enableLeaveBtnS", 
    "as_enableReadyBtnS", 
    "as_refreshPermissionsS", 
    "as_resetReadyButtonCoolDownS", 
    "as_setCoolDownForReadyButtonS", 
    "as_setPlayerStateS", 
    "as_setReadyBtnTooltipS", 
    "as_setRosterListS", 
    "as_toggleReadyBtnS", 
    "canKickPlayer", 
    "canSendInvite", 
    "getClientID", 
    "isLeaveBtnEnabled", 
    "isPlayerCreator", 
    "isPlayerReady", 
    "requestToLeave", 
    "requestToReady", 
    "showFAQWindow", 
    "showPrebattleSendInvitesWindow", 
    "updateReadyBtnState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_enableLeaveBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_enableReadyBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_refreshPermissionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_resetReadyButtonCoolDownS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setCoolDownForReadyButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setPlayerStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, assigned, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setReadyBtnTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setRosterListS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, assigned, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_toggleReadyBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.canKickPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.isLeaveBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.isPlayerCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.isPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.requestToLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.requestToReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.showFAQWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.showPrebattleSendInvitesWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.updateReadyBtnState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.TARGET_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.USER_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.decodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.proto_getter"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.stored_window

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

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.DATA_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.FocusEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_enableLeaveBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setRosterListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setCoolDownForReadyButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.isLeaveBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.showPrebattleSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.requestToReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.updateReadyBtnState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_enableReadyBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.canKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setReadyBtnTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.requestToLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_toggleReadyBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_refreshPermissionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.isPlayerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_setPlayerStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindowMeta.as_resetReadyButtonCoolDownS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.TARGET_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PREBATTLE_PLAYERS_SORT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.MESSENGER_VIEW_ALIAS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.stored_window - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.USER_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.PrebattleWindowMeta.PrebattleWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isReadyBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.showFAQWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isLeaveBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.chat (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.requestToReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._PrebattleWindow__handlePrbChannelControllerInited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._setRosterList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.requestToKickPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.showPrebattleSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._isInLegacyPreBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._handleCurrentVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.requestToLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow.isPlayerCreator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PrebattleWindow._closeSendInvitesWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ICraftmachineController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ICraftmachineController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ICraftmachineController.getModuleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **IMPORTS** -> gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleWindow.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)