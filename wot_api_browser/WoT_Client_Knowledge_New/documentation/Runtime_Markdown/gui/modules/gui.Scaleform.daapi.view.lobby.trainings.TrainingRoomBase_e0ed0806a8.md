# gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase
- **Objects:** 298
- **Updated:** 2026-12-02 11:02:18

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/TrainingRoomBase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ArenaType", 
    "AssignLegacyCtx", 
    "BATTLE_TYPES", 
    "BATTLE_TYPES_ICONS", 
    "BigWorld", 
    "CTRL_ENTITY_TYPE", 
    "ChangeArenaGuiCtx", 
    "ChangeArenaVoipCtx", 
    "CoolDownEvent", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "HANGAR_LOADING_STATE", 
    "ICONS_SIZES", 
    "IItemsCache", 
    "ILegacyListener", 
    "ILobbyContext", 
    "IStatisticsCollector", 
    "LeavePrbAction", 
    "LobbySubView", 
    "LobbySubViewEnv", 
    "MessengerStorageDescriptor", 
    "OBSERVERS_BONUS_TYPES", 
    "POP_UP_CRITERIA", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_MAX_OBSERVERS_IN_TEAM", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_SETTING_NAME", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SYSTEM_MESSAGES", 
    "SetPlayerObserverStateCtx", 
    "SetPlayerStateCtx", 
    "SetTeamStateCtx", 
    "SwapTeamsCtx", 
    "SystemMessages", 
    "TRAININGS_SOUND_SPACE", 
    "TrainingEntity", 
    "TrainingRoomBase", 
    "TrainingRoomBaseMeta", 
    "UsersStorage", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "decodeRoster", 
    "dependency", 
    "events", 
    "formatters", 
    "g_eventDispatcher", 
    "g_messengerEvents", 
    "getAllTrainingRoomHandlers", 
    "getPlayersSortKey", 
    "getTrainingRoomHandler", 
    "i18n", 
    "int2roman", 
    "passCensor", 
    "proto_getter", 
    "text_styles", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AssignLegacyCtx__errorString", 
    "_AssignLegacyCtx__pID", 
    "_AssignLegacyCtx__roster", 
    "getLastErrorString", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster", 
    "onResponseReceived", 
    "setErrorString"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ASSAULT", 
    "ASSAULT1", 
    "ASSAULT2", 
    "CLAN", 
    "COMP7", 
    "CTF", 
    "CTF_30X30", 
    "DOMINATION", 
    "DOMINATION_30X30", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_TRAINING", 
    "ESCORT", 
    "EVENT", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FORTIFICATION", 
    "HISTORICAL", 
    "NATION", 
    "NEUTRAL", 
    "RANDOM", 
    "RANKED", 
    "RANKED_10X10", 
    "RESOURCE_POINT", 
    "SQUAD", 
    "TEAM", 
    "TEAM_7X7", 
    "TRAINING", 
    "platoon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CTRL_ENTITY_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChangeArenaVoipCtx__channels", 
    "getChannels", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CoolDownEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ACTION", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PREBATTLE", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ICONS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LeavePrbAction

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubViewEnv

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.POP_UP_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_MAX_OBSERVERS_IN_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_SETTING_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ARENA_TYPE_ID", 
    "ARENA_VOIP_CHANNELS", 
    "BATTLES_LIMIT", 
    "BATTLE_TYPE", 
    "COMMENT", 
    "CREATOR", 
    "CURRENT_USER_STATUS", 
    "DEFAULT_ROSTER", 
    "DESTROY_IF_CREATOR_OUT", 
    "DIVISION", 
    "EXTRA_DATA", 
    "IS_OPENED", 
    "LIMITS", 
    "ROUND_LENGTH", 
    "START_TIME", 
    "SWITCH_TEAMS", 
    "VEHICLE_LOCK_MODE", 
    "WINNER_IF_DRAW", 
    "WINS_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PROTO_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.REQUEST_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SetPlayerObserverStateCtx__isObserver", 
    "doVehicleValidation", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isObserver"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.isObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.doVehicleValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getLastErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.setErrorString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SetTeamStateCtx__gamePlayMask", 
    "_SetTeamStateCtx__isReadyState", 
    "_SetTeamStateCtx__team", 
    "getGamePlayMask", 
    "getRequestType", 
    "getTeam", 
    "isReadyState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.isReadyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TRAININGS_SOUND_SPACE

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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__enterTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onPlayerReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onSettingChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateTrainingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__validateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resetResult)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._validateStatusIfModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.canPlayerDoAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaGui

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaVoip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeUserObserverStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getRosters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getTeamLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.hasGUIPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pID, roster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, propertyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_TrainingRoomBase__battleTypeIcon", 
    "_TrainingRoomBase__changeTrainingRoomSettings", 
    "_TrainingRoomBase__currentPlayerEntered", 
    "_TrainingRoomBase__doStartTraining", 
    "_TrainingRoomBase__getAdditionalInfo", 
    "_TrainingRoomBase__getCreatorFromRosters", 
    "_TrainingRoomBase__getErrorClientMessageData", 
    "_TrainingRoomBase__getMaxPlayersInTeam", 
    "_TrainingRoomBase__getPlayersMaxCount", 
    "_TrainingRoomBase__isActorAssigned", 
    "_TrainingRoomBase__me_onUserActionReceived", 
    "_TrainingRoomBase__showSettings", 
    "_TrainingRoomBase__swapTeamsInMinimap", 
    "_TrainingRoomBase__trainingArenaGuiType", 
    "_addListeners", 
    "_closeWindow", 
    "_closeWindows", 
    "_dispose", 
    "_doLeave", 
    "_handleSetPrebattleCoolDown", 
    "_isObserverModeEnabled", 
    "_makeAccountsData", 
    "_populate", 
    "_removeListeners", 
    "_showActionErrorMessage", 
    "_showRosters", 
    "_updateStartButton", 
    "_updateTrainingRoom", 
    "bwProto", 
    "canAssignToTeam", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canDestroyRoom", 
    "canSendInvite", 
    "canStartBattle", 
    "changeTeam", 
    "closeTrainingRoom", 
    "getPlayerTeam", 
    "itemsCache", 
    "lobbyContext", 
    "onEscape", 
    "onFocusIn", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived", 
    "onTryClosing", 
    "onWindowMinimize", 
    "selectCommonVoiceChat", 
    "selectObserver", 
    "showPrebattleInvitationsForm", 
    "showTrainingSettings", 
    "startTraining", 
    "statsCollector", 
    "swapTeams", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__battleTypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__doStartTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__isActorAssigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__showSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._isObserverModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._makeAccountsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showActionErrorMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateStartButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canDestroyRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.changeTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.closeTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectCommonVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showPrebattleInvitationsForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showTrainingSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.startTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "as_disableControlsS", 
    "as_enabledCloseButtonS", 
    "as_setArenaVoipChannelsS", 
    "as_setInfoS", 
    "as_setObserverS", 
    "as_setOtherS", 
    "as_setPlayerStateInOtherS", 
    "as_setPlayerStateInTeam1S", 
    "as_setPlayerStateInTeam2S", 
    "as_setPlayerTagsInOtherS", 
    "as_setPlayerTagsInTeam1S", 
    "as_setPlayerTagsInTeam2S", 
    "as_setStartButtonStateS", 
    "as_setTeam1S", 
    "as_setTeam2S", 
    "as_startCoolDownObserverS", 
    "as_startCoolDownSettingS", 
    "as_startCoolDownSwapButtonS", 
    "as_startCoolDownVoiceChatS", 
    "as_updateCommentS", 
    "as_updateMapS", 
    "as_updateTimeoutS", 
    "canAssignToTeam", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canDestroyRoom", 
    "canSendInvite", 
    "canStartBattle", 
    "changeTeam", 
    "closeTrainingRoom", 
    "getPlayerTeam", 
    "onEscape", 
    "selectCommonVoiceChat", 
    "selectObserver", 
    "showPrebattleInvitationsForm", 
    "showTrainingSettings", 
    "startTraining", 
    "swapTeams"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_disableControlsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_enabledCloseButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setArenaVoipChannelsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVoipChannels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setObserverS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isObserver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setOtherS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInOtherS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam1S

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam2S

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, stateString, vContourIcon, vShortName, vLevel, igrType, badgeVisualVO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInOtherS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam1S

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam2S

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setStartButtonStateS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam1S

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam2S

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownObserverS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSettingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSwapButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownVoiceChatS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateCommentS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commentStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateMapS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, maxPlayersCount, arenaName, title, arenaSubType, descriptionStr, battleTypeIco, additionalInfo, isObserverModeEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateTimeoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLenString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canDestroyRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.changeTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.closeTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectCommonVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isObserver)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showPrebattleInvitationsForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showTrainingSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.startTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.decodeRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.g_eventDispatcher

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.getAllTrainingRoomHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.getPlayersSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (playerSortKeyType=1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.getTrainingRoomHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter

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

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter"
}

### gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.update (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.AssignLegacyCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubViewEnv - **INHERITS** -> gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **INHERITS** -> gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.showGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.assign (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingEntity.getRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SwapTeamsCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CoolDownEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._isObserverModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__battleTypeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateStartButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__doStartTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__showSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._closeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase._TrainingRoomBase__isActorAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.POP_UP_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ICONS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetTeamStateCtx.getGamePlayMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSwapButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateCommentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateMapS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_enabledCloseButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_updateTimeoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam1S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam2S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam1S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInOtherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setStartButtonStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownSettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setOtherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInTeam1S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_disableControlsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownVoiceChatS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_startCoolDownObserverS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setTeam2S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setObserverS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setArenaVoipChannelsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerStateInTeam2S (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.as_setPlayerTagsInOtherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBaseMeta.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaGuiCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerObserverStateCtx.isObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.PREBATTLE_SETTING_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.ChangeArenaVoipCtx.getChannels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.trainings.formatters (Runtime module namespace reference)