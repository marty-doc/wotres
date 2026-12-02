# gui.prb_control.entities.base.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.ctx
- **Objects:** 43
- **Updated:** 2026-12-02 11:15:05

## Objects

### gui.prb_control.entities.base.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "CTRL_ENTITY_TYPE_NAMES", 
    "CreatePrbEntityCtx", 
    "FUNCTIONAL_FLAG", 
    "INVITE_COMMENT_MAX_LENGTH", 
    "LeavePrbAction", 
    "PrbAction", 
    "PrbCtrlRequestCtx", 
    "REQUEST_TYPE", 
    "ReprInjector", 
    "RequestCtx", 
    "SendInvitesCtx", 
    "convertFlagsToNames", 
    "truncate_utf8", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.CTRL_ENTITY_TYPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.ctx.CreatePrbEntityCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_CreatePrbEntityCtx__initCtx", 
    "clear", 
    "getInitCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.ctx.CreatePrbEntityCtx.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.CreatePrbEntityCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.ctx.CreatePrbEntityCtx.getInitCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.CreatePrbEntityCtx"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.entities.base.ctx.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.ctx.INVITE_COMMENT_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.entities.base.ctx.LeavePrbAction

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_PrbCtrlRequestCtx__ctrlType", 
    "_PrbCtrlRequestCtx__entityID", 
    "_PrbCtrlRequestCtx__entityType", 
    "_PrbCtrlRequestCtx__flags", 
    "_PrbCtrlRequestCtx__isForced", 
    "addFlags", 
    "clearFlags", 
    "getCtrlType", 
    "getCtrlTypeName", 
    "getEnityID", 
    "getEntityType", 
    "getFlags", 
    "getFlagsToStrings", 
    "hasFlags", 
    "isForced", 
    "removeFlags", 
    "setForced"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.addFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getEnityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.hasFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.isForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.removeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.setForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.REQUEST_TYPE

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.ReprInjector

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

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.RequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_callback", 
    "_waitingID", 
    "clear", 
    "getCooldown", 
    "getRequestType", 
    "getSingulizerKey", 
    "getWaitingID", 
    "isProcessing", 
    "onResponseReceived", 
    "setWaitingID", 
    "startProcessing", 
    "stopProcessing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.getSingulizerKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.getWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.isProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.ctx.RequestCtx.onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.setWaitingID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitingID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.ctx.RequestCtx.startProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.ctx.RequestCtx.stopProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.RequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.ctx.SendInvitesCtx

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

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.entities.base.ctx.SendInvitesCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.SendInvitesCtx"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.entities.base.ctx.SendInvitesCtx.getDatabaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.SendInvitesCtx"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.entities.base.ctx.SendInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.ctx.SendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Social Features and Communication

### gui.prb_control.entities.base.ctx.convertFlagsToNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.ctx.truncate_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str, maxbytes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.prb_control.entities.base.ctx.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.RequestCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.getWaitingID (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.clear (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.getSingulizerKey (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.isProcessing (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.stopProcessing (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.setWaitingID (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.RequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.RequestCtx.startProcessing (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.SendInvitesCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.SendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.SendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.SendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.SendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.SendInvitesCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.CreatePrbEntityCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.CreatePrbEntityCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.CreatePrbEntityCtx.clear (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.CreatePrbEntityCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.CreatePrbEntityCtx.getInitCtx (Runtime class dictionary)
- gui.prb_control.entities.base.ctx - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)