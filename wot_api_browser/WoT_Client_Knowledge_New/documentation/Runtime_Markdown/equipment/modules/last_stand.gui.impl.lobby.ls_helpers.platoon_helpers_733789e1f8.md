# last_stand.gui.impl.lobby.ls_helpers.platoon_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.ls_helpers.platoon_helpers
- **Objects:** 105
- **Updated:** 2026-12-02 11:20:55

## Objects

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/platoon_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_ROLE", 
    "UnitEntity", 
    "absolute_import", 
    "backport", 
    "getPlatoonSlotsData", 
    "slotsPlayerSortKey", 
    "vo_converters"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UNIT_DIFFICULTY_LEVELS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_difficultyLevels

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UNIT_LS_EXTRA_DATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_Data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UNIT_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "_addClientUnitListeners", 
    "_assign", 
    "_buildPermissions", 
    "_clearVehicle", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createRequestProcessor", 
    "_createRosterSettings", 
    "_createVehicelsWatcher", 
    "_doStartBattleRequest", 
    "_doStopBattleRequest", 
    "_getRequestHandlers", 
    "_getRequestProcessor", 
    "_getTimeLeftInIdle", 
    "_isInCoolDown", 
    "_reassign", 
    "_removeClientUnitListeners", 
    "_resetPlayerReadiness", 
    "_setReady", 
    "_setVehicle", 
    "_switchActionsValidator", 
    "_switchRosterSettings", 
    "_unassign", 
    "addListener", 
    "assign", 
    "changeComment", 
    "changeDivision", 
    "changeOpened", 
    "closeSlot", 
    "doAction", 
    "doAutoSearch", 
    "doBattleQueue", 
    "doLeadershipNotificationShown", 
    "exitFromQueue", 
    "fini", 
    "getCandidates", 
    "getCensoredComment", 
    "getComment", 
    "getConfirmDialogMeta", 
    "getCooldownTime", 
    "getExtra", 
    "getFlags", 
    "getID", 
    "getMembers", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayers", 
    "getReadyStates", 
    "getRoster", 
    "getRosterType", 
    "getShowLeadershipNotification", 
    "getSlotState", 
    "getStats", 
    "getUnit", 
    "getVehiclesInfo", 
    "giveLeadership", 
    "hasLockedState", 
    "init", 
    "initEvents", 
    "invite", 
    "isDynamic", 
    "isInQueue", 
    "isPlayerJoined", 
    "isVehiclesReadyToBattle", 
    "kick", 
    "leave", 
    "lock", 
    "rejoin", 
    "resetPlayerReadiness", 
    "resetPlayerState", 
    "restore", 
    "setPlayerReady", 
    "setReserve", 
    "setRostersSlots", 
    "setVehicle", 
    "setVehicleList", 
    "showGUI", 
    "togglePlayerReadyAction", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitFlagsChanged", 
    "unit_onUnitMembersListChanged", 
    "unit_onUnitPlayerAdded", 
    "unit_onUnitPlayerInfoChanged", 
    "unit_onUnitPlayerProfileVehicleChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitPlayerVehDictChanged", 
    "unit_onUnitPlayersListChanged", 
    "unit_onUnitReadyMaskChanged", 
    "unit_onUnitRosterChanged", 
    "unit_onUnitSearchFlagsChanged", 
    "unit_onUnitSettingChanged", 
    "unit_onUnitSizeChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged", 
    "validateLevels"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity._UnitEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._addClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._buildPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._clearVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createCooldownManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createVehicelsWatcher

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStartBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, flags, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStopBattleRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getTimeLeftInIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._reassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._removeClientUnitListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchRosterSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._unassign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.assign

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeDivision

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeOpened

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.closeSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAutoSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doBattleQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doLeadershipNotificationShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCandidates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCensoredComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getComment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getExtra

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getFlags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getMembers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Missions and Objectives

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getReadyStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRoster

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRosterType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getShowLeadershipNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getSlotState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.giveLeadership

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.invite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Social Features and Communication

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isPlayerJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isVehiclesReadyToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.kick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.lock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.rejoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerReadiness

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Store and Purchases

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setPlayerReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setReserve

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setRostersSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicleList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitExtraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Localization and Text

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevFlags, nextFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerProfileVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, playerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRoleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerVehDictChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitReadyMaskChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMask, nextMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSearchFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, opCode, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSizeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehInvID, vehTypeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehiclesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.validateLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Security and Validation

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.getPlatoonSlotsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.slotsPlayerSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (slot)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.rally.vo_converters (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **INHERITS** -> gui.prb_control.entities.base.unit.entity._UnitEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setRostersSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.restore (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicleList (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getReadyStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._reassign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerReadiness (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStopBattleRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._removeClientUnitListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getSlotState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.initEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isDynamic (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.kick (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.hasLockedState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitReadyMaskChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCooldownTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerVehDictChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.invite (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getExtra (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayers (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.rejoin (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._assign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._clearVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setReserve (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getStats (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isVehiclesReadyToBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.giveLeadership (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getComment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.resetPlayerState (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeComment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRequestProcessor (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.leave (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestHandlers (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createVehicelsWatcher (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.showGUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCensoredComment (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.changeDivision (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._buildPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.lock (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getID (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getRequestProcessor (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getVehiclesInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getMembers (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createRosterSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getShowLeadershipNotification (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRoster (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.closeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.exitFromQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._doStartBattleRequest (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getCandidates (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getRosterType (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._createCooldownManager (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.addListener (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isPlayerJoined (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._addClientUnitListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSearchFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._unassign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.validateLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.doLeadershipNotificationShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._switchRosterSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.getUnit (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.setPlayerReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSizeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._getTimeLeftInIdle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.assign (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._setVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity._resetPlayerReadiness (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity - **DECLARES_METHOD** -> last_stand.gui.impl.lobby.ls_helpers.platoon_helpers.UnitEntity.unit_onUnitMembersListChanged (Runtime class dictionary)