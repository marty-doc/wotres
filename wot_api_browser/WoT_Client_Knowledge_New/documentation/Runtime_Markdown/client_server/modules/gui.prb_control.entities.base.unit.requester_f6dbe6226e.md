# gui.prb_control.entities.base.unit.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.requester
- **Objects:** 20
- **Updated:** 2026-12-02 11:15:17

## Objects

### gui.prb_control.entities.base.unit.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IUnitRequestProcessor", 
    "LOG_ERROR", 
    "UNIT_ERROR", 
    "UnitRequestProcessor", 
    "prb_getters", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.requester.UNIT_ERROR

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

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_UnitRequestProcessor__entity", 
    "_UnitRequestProcessor__requests", 
    "_onResponseReceived", 
    "_sendNextRequest", 
    "_sendRequest", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init", 
    "unitMgr_onUnitErrorReceived", 
    "unitMgr_onUnitResponseReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor._onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor._sendNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, chain, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.unitMgr_onUnitErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, unitMgrID, errorCode, errorStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.unitMgr_onUnitResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.requester.UnitRequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

## Relationships

- gui.prb_control.entities.base.unit.requester - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.requester - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.IUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **INHERITS** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor (Runtime class __bases__)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor._onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor._sendRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor._sendNextRequest (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.unitMgr_onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.entities.base.unit.requester.UnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.requester.UnitRequestProcessor.unitMgr_onUnitResponseReceived (Runtime class dictionary)