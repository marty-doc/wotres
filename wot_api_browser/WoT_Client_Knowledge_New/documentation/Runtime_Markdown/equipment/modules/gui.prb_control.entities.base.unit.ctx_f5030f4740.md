# gui.prb_control.entities.base.unit.ctx

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.unit.ctx
- **Objects:** 96
- **Updated:** 2026-12-02 11:15:16

## Objects

### gui.prb_control.entities.base.unit.ctx

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/unit/ctx.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AcceptSearchUnitCtx", 
    "AssignUnitCtx", 
    "AutoSearchUnitCtx", 
    "BattleQueueUnitCtx", 
    "ChangeCommentUnitCtx", 
    "ChangeDivisionUnitCtx", 
    "ChangeOpenedUnitCtx", 
    "CloseSlotUnitCtx", 
    "CreateUnitCtx", 
    "DeclineSearchUnitCtx", 
    "GiveLeadershipUnitCtx", 
    "JoinUnitCtx", 
    "JoinUnitModeCtx", 
    "KickPlayerUnitCtx", 
    "LeaveUnitCtx", 
    "LockUnitCtx", 
    "PrbCtrlRequestCtx", 
    "ReprInjector", 
    "RosterSlotCtx", 
    "SetReadyUnitCtx", 
    "SetRostersSlotsUnitCtx", 
    "SetVehicleUnitCtx", 
    "SetVehiclesUnitCtx", 
    "UNIT_SLOT", 
    "UnitRequestCtx", 
    "_CTRL_ENTITY_TYPE", 
    "_REQUEST_TYPE", 
    "_UNDEFINED", 
    "gameplay_ctx", 
    "prb_getters", 
    "settings", 
    "truncate_utf8"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AcceptSearchUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AcceptSearchUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AcceptSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.AssignUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AssignUnitCtx__pID", 
    "_AssignUnitCtx__slotIdx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx", 
    "isRemove"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AssignUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AssignUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AssignUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.isRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AssignUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AutoSearchUnitCtx__action", 
    "_AutoSearchUnitCtx__vehTypes", 
    "getAction", 
    "getActionName", 
    "getRequestType", 
    "getVehTypes", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getVehTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.isRequestToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleQueueUnitCtx__isActionStartBattle", 
    "getDemoArenaTypeID", 
    "getGamePlayMask", 
    "getRequestType", 
    "mmData", 
    "selectVehInvID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx.getDemoArenaTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx.getGamePlayMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeCommentUnitCtx__comment", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx.isCommentChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChangeDivisionUnitCtx__divisionID", 
    "getDivisionID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx.getDivisionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ChangeOpenedUnitCtx__isOpened", 
    "getRequestType", 
    "isOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_CloseSlotUnitCtx__isClosed", 
    "_CloseSlotUnitCtx__slotIdx", 
    "getRequestType", 
    "getSlotIdx", 
    "isClosed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx.isClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.CreateUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CreateUnitCtx__rosterID", 
    "getRequestType", 
    "getRosterID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.CreateUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.CreateUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.CreateUnitCtx.getRosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.CreateUnitCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.DeclineSearchUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.DeclineSearchUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.DeclineSearchUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_GiveLeadershipUnitCtx__databaseID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.JoinUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_JoinUnitCtx__slotIdx", 
    "_JoinUnitCtx__unitMgrID", 
    "getID", 
    "getRequestType", 
    "getSlotIdx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.JoinUnitCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.JoinUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.JoinUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.JoinUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.JoinUnitCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.JoinUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.JoinUnitModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.unit.ctx.JoinUnitModeCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.JoinUnitModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerUnitCtx__databaseID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCooldown", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.LockUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LockUnitCtx__isLocked", 
    "getRequestType", 
    "isLocked"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.LockUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.LockUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.LockUnitCtx.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.LockUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx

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

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.addFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getEnityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.hasFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.isForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.removeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.setForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.ReprInjector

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

### gui.prb_control.entities.base.unit.ctx.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.ReprInjector"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.RosterSlotCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCriteria"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.RosterSlotCtx.getCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.RosterSlotCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetReadyUnitCtx__isReady", 
    "getRequestType", 
    "isReady", 
    "resetVehicle"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetRostersSlotsUnitCtx__items", 
    "addRosterSlot", 
    "getRequestType", 
    "getRosterSlots"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx.addRosterSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rosterSlotIdx, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx.getRosterSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SetVehicleUnitCtx__vehInvID", 
    "_SetVehicleUnitCtx__vehTypeCD", 
    "getRequestType", 
    "getVehInvID", 
    "getVehTypeCD", 
    "setReady"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx.getVehInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx.getVehTypeCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SetVehiclesUnitCtx__vehsList", 
    "getCooldown", 
    "getRequestType", 
    "getVehsList"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx.getVehsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.entities.base.unit.ctx.UNIT_SLOT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.UnitRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getCooldown", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.UnitRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx.UnitRequestCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.prb_control.entities.base.unit.ctx._CTRL_ENTITY_TYPE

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

### gui.prb_control.entities.base.unit.ctx._REQUEST_TYPE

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

### gui.prb_control.entities.base.unit.ctx._UNDEFINED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prb_control.entities.base.unit.ctx.truncate_utf8

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (utf8str, maxbytes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.prb_control.entities.base.unit.ctx._REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.LockUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.LockUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.LockUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.LockUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.LockUnitCtx.isLocked (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.DeclineSearchUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.DeclineSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.DeclineSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx.isClosed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.CloseSlotUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ReprInjector - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.GiveLeadershipUnitCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeDivisionUnitCtx.getDivisionID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetReadyUnitCtx.isReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AcceptSearchUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.AcceptSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AcceptSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.BattleQueueUnitCtx.getDemoArenaTypeID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.UnitRequestCtx - **INHERITS** -> gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.UnitRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.UnitRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeOpenedUnitCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.ChangeCommentUnitCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.LeaveUnitCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx.getVehInvID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetVehicleUnitCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.KickPlayerUnitCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.RosterSlotCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.RosterSlotCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.RosterSlotCtx.getCriteria (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.ctx - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.ctx._CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.JoinUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.JoinUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.JoinUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.JoinUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.JoinUnitCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.JoinUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.JoinUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getAction (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.isRequestToStart (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getActionName (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AutoSearchUnitCtx.getVehTypes (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AssignUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.isRemove (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.AssignUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.AssignUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx.getRosterSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetRostersSlotsUnitCtx.addRosterSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx.getVehsList (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.SetVehiclesUnitCtx.getCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.CreateUnitCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.CreateUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.CreateUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx.CreateUnitCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.CreateUnitCtx.getRosterID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.ctx - **IMPORTS** -> account_helpers.gameplay_ctx (Runtime module namespace reference)
- gui.prb_control.entities.base.unit.ctx.JoinUnitModeCtx - **INHERITS** -> gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.ctx.JoinUnitModeCtx - **DECLARES_METHOD** -> gui.prb_control.entities.base.unit.ctx.JoinUnitModeCtx.getID (Runtime class dictionary)