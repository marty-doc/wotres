# gui.prb_control.entities.base.squad.actions_handler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.squad.actions_handler
- **Objects:** 83
- **Updated:** 2026-12-02 11:15:12

## Objects

### gui.prb_control.entities.base.squad.actions_handler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/squad/actions_handler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AbstractActionsHandler", 
    "AsyncReturn", 
    "FUNCTIONAL_FLAG", 
    "MessengerStorageDescriptor", 
    "R", 
    "REQUEST_TYPE", 
    "SendInvitesCtx", 
    "SquadActionsHandler", 
    "SystemMessages", 
    "UsersStorage", 
    "await_callback", 
    "checkVehicleAmmoFull", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "showPlatoonInfoDialog", 
    "showPlatoonWarningDialog", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_sendBattleQueueRequest", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "executeRestore", 
    "exitFromQueue", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "showGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler._sendBattleQueueRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.executeRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.showGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.FUNCTIONAL_FLAG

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.MessengerStorageDescriptor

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

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.MessengerStorageDescriptor"
}

**Additional Topics:** Events and Handlers, User Interface, Python API and Object Model, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### gui.prb_control.entities.base.squad.actions_handler.REQUEST_TYPE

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

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx.getDatabaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_checkVehicleAmmo", 
    "_getTeamReady", 
    "_goToQueueUI", 
    "_isSquadHavePlayersInBattle", 
    "_loadWindow", 
    "_onKickedFromQueue", 
    "_setCreatorReady", 
    "_showInviteSentMessage", 
    "_updateSquadCtx", 
    "_validateUnitState", 
    "clear", 
    "execute", 
    "executeFini", 
    "executeInit", 
    "exitFromQueue", 
    "processInvites", 
    "setPlayerInfoChanged", 
    "setPlayersChanged", 
    "setUnitChanged", 
    "usersStorage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._getTeamReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (slotPlayer, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._loadWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._setCreatorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._showInviteSentMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._updateSquadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initCtx, squadCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._validateUnitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Security and Validation

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.executeFini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.executeInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.processInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountsToInvite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Social Features and Communication

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.setPlayersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.setUnitChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.squad.actions_handler.UsersStorage"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Client-Server Communication, User Interface

### gui.prb_control.entities.base.squad.actions_handler.checkVehicleAmmoFull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_handler.g_currentVehicle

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

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.prb_control.entities.base.squad.actions_handler.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.showPlatoonInfoDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.prb_control.entities.base.squad.actions_handler.showPlatoonWarningDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Logging and Diagnostics

### gui.prb_control.entities.base.squad.actions_handler.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.prb_control.entities.base.squad.actions_handler.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- gui.prb_control.entities.base.squad.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.actions_handler.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **INHERITS** -> gui.prb_control.entities.base.unit.actions_handler.AbstractActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._setCreatorReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._checkVehicleAmmo (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.processInvites (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._updateSquadCtx (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._loadWindow (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._getTeamReady (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler._showInviteSentMessage (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SquadActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.actions_handler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.base.squad.actions_handler.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.actions_handler.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.reduce (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.all (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getUser (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.removeUser (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getCount (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.removeTags (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.setUser (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.isClanMember (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage._getCachedData (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage._setCachedData (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.addUser (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getList (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.switch (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.UsersStorage - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.setUnitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.executeInit (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.clear (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.setPlayersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.execute (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.executeRestore (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.setPlayerInfoChanged (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler._sendBattleQueueRequest (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.AbstractActionsHandler.executeFini (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.squad.actions_handler.SendInvitesCtx.getComment (Runtime class dictionary)