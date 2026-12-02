# gui.prb_control.entities.e_sport.unit.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.prb_control.entities.e_sport.unit.requester
- **Objects:** 17
- **Updated:** 2026-12-02 11:15:21

## Objects

### gui.prb_control.entities.e_sport.unit.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/e_sport/unit/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BigWorld", 
    "UNIT_ERROR", 
    "UnitAutoSearchHandler", 
    "_logDeprecationError", 
    "_logger", 
    "g_eventDispatcher", 
    "logging", 
    "time", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UNIT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 116, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "accept", 
    "decline", 
    "fini", 
    "getAcceptDelta", 
    "getTimeLeftInSearch", 
    "init", 
    "initEvents", 
    "isInSearch", 
    "start", 
    "stop", 
    "unitBrowser_onErrorReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.decline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getAcceptDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, acceptDeadlineUTC)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getTimeLeftInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.unitBrowser_onErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester._logDeprecationError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.prb_control.entities.e_sport.unit.requester.g_eventDispatcher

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

## Relationships

- gui.prb_control.entities.e_sport.unit.requester - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.e_sport.unit.requester - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.requester - **IMPORTS** -> time (Runtime module namespace reference)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.decline (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.isInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.initEvents (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.stop (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.accept (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.fini (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.start (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.init (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.unitBrowser_onErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getAcceptDelta (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler - **DECLARES_METHOD** -> gui.prb_control.entities.e_sport.unit.requester.UnitAutoSearchHandler.getTimeLeftInSearch (Runtime class dictionary)
- gui.prb_control.entities.e_sport.unit.requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)