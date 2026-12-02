# gui.prb_control.entities.stronghold.unit.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.prb_control.entities.stronghold.unit.requester
- **Objects:** 134
- **Updated:** 2026-12-02 11:15:35

## Objects

### gui.prb_control.entities.stronghold.unit.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/stronghold/unit/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "IUnitRequestProcessor", 
    "IWebController", 
    "LOG_ERROR", 
    "PrbCtrlRequestCtx", 
    "SoftException", 
    "StrongholdAssignCtx", 
    "StrongholdBattleQueueCtx", 
    "StrongholdChangeOpenedCtx", 
    "StrongholdGiveLeadershipCtx", 
    "StrongholdJoinBattleCtx", 
    "StrongholdKickPlayerCtx", 
    "StrongholdLeaveCtx", 
    "StrongholdMatchmakingInfoCtx", 
    "StrongholdSendInvitesCtx", 
    "StrongholdSetEquipmentCommanderCtx", 
    "StrongholdSetReadyCtx", 
    "StrongholdSetReserveCtx", 
    "StrongholdSetSlotVehicleTypeFilter", 
    "StrongholdSetSlotVehiclesFilter", 
    "StrongholdSetVehicleCtx", 
    "StrongholdStopPlayersMatchingCtx", 
    "StrongholdUnassignCtx", 
    "StrongholdUnitRequestProcessor", 
    "StrongholdUnsetReserveCtx", 
    "adisp_process", 
    "dependency", 
    "prb_getters", 
    "settings", 
    "typing"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.requester.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.prb_control.entities.stronghold.unit.requester.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.addFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.clearFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlTypeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEnityID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlagsToStrings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.hasFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.isForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.removeFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.setForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_StrongholdAssignCtx__isRemove", 
    "_StrongholdAssignCtx__pID", 
    "_StrongholdAssignCtx__slotIdx", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdBattleQueueCtx__action", 
    "fromPrbCtx", 
    "getRequestType", 
    "isRequestToStart"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.isRequestToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdChangeOpenedCtx__isOpened", 
    "fromPrbCtx", 
    "getRequestType", 
    "isOpened"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_StrongholdGiveLeadershipCtx__databaseID", 
    "_StrongholdGiveLeadershipCtx__pID", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdKickPlayerCtx__pID", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdSendInvitesCtx__comment", 
    "_StrongholdSendInvitesCtx__databaseIDs", 
    "fromPrbCtx", 
    "getComment", 
    "getDatabaseIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getDatabaseIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdSetEquipmentCommanderCtx__pID", 
    "_StrongholdSetEquipmentCommanderCtx__role", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType", 
    "getRole"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, User Interface

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdSetReadyCtx__isReady", 
    "fromPrbCtx", 
    "getRequestType", 
    "isReady"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdSetReserveCtx__isRemove", 
    "_StrongholdSetReserveCtx__reserveID", 
    "fromPrbCtx", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getIsRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getReserveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdSetSlotVehicleTypeFilter__slotIdx", 
    "_StrongholdSetSlotVehicleTypeFilter__vehicleTypes", 
    "fromPrbCtx", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehicleTypes"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdSetSlotVehiclesFilter__slotIdx", 
    "_StrongholdSetSlotVehiclesFilter__vehicles", 
    "fromPrbCtx", 
    "getRequestType", 
    "getSlotIdx", 
    "getVehicles"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getSlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_StrongholdSetVehicleCtx__vehTypeCD", 
    "fromPrbCtx", 
    "getRequestType", 
    "getVehTypeCD"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getVehTypeCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromPrbCtx", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_StrongholdUnassignCtx__isRemove", 
    "_StrongholdUnassignCtx__pID", 
    "fromPrbCtx", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_sendNextRequest", 
    "_sendRequest", 
    "clansCtrl", 
    "doRawRequest", 
    "doRequest", 
    "doRequestChain", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.requester.IUnitRequestProcessor"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendNextRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRawRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequestChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx, chain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdUnsetReserveCtx__isRemove", 
    "_StrongholdUnsetReserveCtx__reserveID", 
    "fromPrbCtx", 
    "getIsRemove", 
    "getRequestType", 
    "getReserveID"
  ], 
  "bases": [
    "gui.wgcg.strongholds.contexts.StrongholdRequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.fromPrbCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prbCtx, unitMgrId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getIsRemove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getReserveID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.prb_control.entities.stronghold.unit.requester.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReserveCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdBattleQueueCtx.isRequestToStart (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.invalidate (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.addListener (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.requestUsers (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.stop (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.sendRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.login (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.removeListener (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getLimits (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.isAvailable (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_PROPERTY** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.isStarted (Runtime property descriptor)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.start (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.changeState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getStateID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IWebController - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdChangeOpenedCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.isReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetReadyCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdStopPlayersMatchingCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.IUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **INHERITS** -> gui.prb_control.entities.base.requester.IUnitRequestProcessor (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRawRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.fini (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.init (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor.doRequestChain (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnitRequestProcessor._sendNextRequest (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.getDatabaseIDs (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSendInvitesCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnassignCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdLeaveCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdMatchmakingInfoCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdAssignCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdGiveLeadershipCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdKickPlayerCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester - **IMPORTS** -> gui.prb_control.settings (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdJoinBattleCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetEquipmentCommanderCtx.getRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.getVehTypeCD (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetVehicleCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehicleTypeFilter.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getVehicles (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdSetSlotVehiclesFilter.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx - **INHERITS** -> gui.wgcg.strongholds.contexts.StrongholdRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getIsRemove (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.fromPrbCtx (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.StrongholdUnsetReserveCtx.getReserveID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx - **DECLARES_METHOD** -> gui.prb_control.entities.stronghold.unit.requester.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)