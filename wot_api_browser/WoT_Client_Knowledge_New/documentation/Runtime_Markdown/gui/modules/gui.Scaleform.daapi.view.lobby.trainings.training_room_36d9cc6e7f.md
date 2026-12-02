# gui.Scaleform.daapi.view.lobby.trainings.training_room

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.trainings.training_room
- **Objects:** 89
- **Updated:** 2026-12-02 11:02:19

## Objects

### gui.Scaleform.daapi.view.lobby.trainings.training_room

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/trainings/training_room.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ChannelCarouselEvent", 
    "EVENT_BUS_SCOPE", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_ROSTER", 
    "PREBATTLE_TYPE", 
    "R", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SPECIAL_CLIENT_WINDOWS", 
    "TrainingRoom", 
    "TrainingRoomBase", 
    "TrainingSettingsCtx", 
    "absolute_import", 
    "channel_num_gen", 
    "events", 
    "g_eventBus", 
    "g_eventDispatcher"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.ChannelCarouselEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ALIASES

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.trainings.training_room.REQUEST_TYPE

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.SPECIAL_CLIENT_WINDOWS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EPIC_TRAINING_LIST", 
    "EPIC_TRAINING_ROOM", 
    "TRAINING_LIST", 
    "TRAINING_ROOM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_TrainingRoom__updateWindowOpenState", 
    "_addListeners", 
    "_closeWindows", 
    "_dispose", 
    "_handleSetPrebattleCoolDown", 
    "_populate", 
    "_removeListeners", 
    "_showRosters", 
    "_updateTrainingRoom", 
    "onRostersChanged", 
    "showTrainingSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._TrainingRoom__updateWindowOpenState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._closeWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._showRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.showTrainingSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase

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

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__battleTypeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__doStartTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__isActorAssigned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__showSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, windowAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._handleSetPrebattleCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._isObserverModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._makeAccountsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showActionErrorMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showRosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateStartButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canAssignToTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangePlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangeSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canDestroyRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canStartBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.changeTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.closeTrainingRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.getPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTryClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onWindowMinimize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectCommonVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showPrebattleInvitationsForm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showTrainingSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.startTraining

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.swapTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrainingSettingsCtx__arenaTypeID", 
    "_TrainingSettingsCtx__isDevBattle", 
    "_TrainingSettingsCtx__roundLen", 
    "areSettingsChanged", 
    "fetch", 
    "getArenaTypeID", 
    "getRoundLen", 
    "isArenaTypeIDChanged", 
    "isDevBattle", 
    "isRoundLenChanged", 
    "setArenaTypeID", 
    "setRoundLen"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.areSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.fetch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isArenaTypeIDChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isDevBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isRoundLenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setRoundLen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roundLen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx"
}

### gui.Scaleform.daapi.view.lobby.trainings.training_room.g_eventDispatcher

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

## Relationships

- gui.Scaleform.daapi.view.lobby.trainings.training_room - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.ChannelCarouselEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.SPECIAL_CLIENT_WINDOWS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **INHERITS** -> gui.Scaleform.daapi.view.meta.TrainingRoomBaseMeta.TrainingRoomBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.swapTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getPlayersMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__currentPlayerEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showActionErrorMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._makeAccountsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__trainingArenaGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.closeTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canStartBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__swapTeamsInMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canSendInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.changeTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._doLeave (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._isObserverModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getCreatorFromRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__battleTypeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangeSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getMaxPlayersInTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.startTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canChangePlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.selectCommonVoiceChat (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.getPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateStartButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__doStartTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__getErrorClientMessageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.showPrebattleInvitationsForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canDestroyRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__changeTrainingRoomSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__showSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase.canAssignToTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._closeWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoomBase._TrainingRoomBase__isActorAssigned (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **INHERITS** -> gui.Scaleform.daapi.view.lobby.trainings.TrainingRoomBase.TrainingRoomBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._closeWindows (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._showRosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom.showTrainingSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingRoom._TrainingRoom__updateWindowOpenState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.PREBATTLE_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isArenaTypeIDChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setArenaTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isDevBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.isRoundLenChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getRoundLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.getArenaTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.fetch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.TrainingSettingsCtx.setRoundLen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trainings.training_room - **IMPORTS** -> messenger.ext.channel_num_gen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.trainings.training_room.SFViewLoadParams.uiImpl (Runtime property descriptor)