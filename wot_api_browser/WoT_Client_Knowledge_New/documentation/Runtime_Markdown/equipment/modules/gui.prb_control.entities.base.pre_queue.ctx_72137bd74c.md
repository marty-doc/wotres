# gui.prb_control.entities.base.pre_queue.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.pre_queue.ctx
- **Objects:** 29
- **Updated:** 2026-12-02 11:15:09

## Objects

### gui.prb_control.entities.base.pre_queue.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/pre_queue/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "DequeueCtx", 
    "FUNCTIONAL_FLAG", 
    "JoinPreQueueModeCtx", 
    "LeavePreQueueCtx", 
    "PrbCtrlRequestCtx", 
    "QueueCtx", 
    "REQUEST_TYPE", 
    "ReprInjector", 
    "_PreQueueRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.CTRL_ENTITY_TYPE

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.FUNCTIONAL_FLAG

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx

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

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.addFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEnityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.hasFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.isForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.removeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.setForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.QueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.QueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.REQUEST_TYPE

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

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.pre_queue.ctx.ReprInjector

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.pre_queue.ctx.ReprInjector"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

## Relationships

- gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.QueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.QueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.pre_queue.ctx.DequeueCtx.getRequestType (Runtime class dictionary)