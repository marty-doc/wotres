# fun_random.gui.prb_control.entities.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/fun_random.gui.prb_control.entities.pre_queue.entity
- **Objects:** 145
- **Updated:** 2026-12-02 10:59:50

## Objects

### fun_random.gui.prb_control.entities.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/prb_control/entities/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "FUN_EVENT_ID_KEY", 
    "FunAssetPacksMixin", 
    "FunRandomActionsValidator", 
    "FunRandomEntity", 
    "FunRandomEntryPoint", 
    "FunRandomPermissions", 
    "FunRandomQueueCtx", 
    "FunRandomScheduler", 
    "FunRandomSquadEntryPoint", 
    "FunRandomVehiclesWatcher", 
    "IFunRandomController", 
    "JoinFunPreQueueModeCtx", 
    "PREBATTLE_ACTION_NAME", 
    "PRE_QUEUE_JOIN_ERRORS", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "UNKNOWN_EVENT_ID", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "g_prbCtrlEvents", 
    "logging", 
    "notifyCaller", 
    "typing", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FUN_EVENT_ID_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

funEventID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createStateValidator", 
    "_createVehiclesValidator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomEntryPoint__abortSelection", 
    "_FunRandomEntryPoint__funRandomController", 
    "makeDefCtx", 
    "select", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint._FunRandomEntryPoint__abortSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunRandomQueueCtx__desiredSubModeID", 
    "_FunRandomQueueCtx__vInventoryID", 
    "getDesiredSubModeID", 
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FunRandomScheduler__getDesiredSubModeID", 
    "_FunRandomScheduler__getSubModeName", 
    "_FunRandomScheduler__onDesiredSubSelection", 
    "_FunRandomScheduler__onDesiredSubUpdate", 
    "_checkEventEnding", 
    "_getController", 
    "_getMessageParams", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__getSubModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__onDesiredSubSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__onDesiredSubUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._checkEventEnding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._getMessageParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._hasConfiguredNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._isEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunRandomSquadEntryPoint__abortSelection", 
    "_FunRandomSquadEntryPoint__funRandomController", 
    "_doCreate", 
    "makeDefCtx", 
    "select", 
    "setExtData"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint._FunRandomSquadEntryPoint__abortSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint._doCreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unitMgr, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint.setExtData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_FunRandomVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getAllowedVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getForbiddenVehicleClasses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getForbiddenVehicleTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getValidLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunHiddenVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunProgressions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubModesHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubModesInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubscription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.hiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.isFunRandomPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.isOnlyFunRandomVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.notifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.progressions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.setDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.subModesHolder

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.subModesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.subscription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.JoinFunPreQueueModeCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_JoinFunPreQueueModeCtx__desiredSubModeID", 
    "getDesiredSubModeID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.JoinFunPreQueueModeCtx.getDesiredSubModeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.JoinFunPreQueueModeCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "NOT_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "_validateParentControl", 
    "dequeue", 
    "doAction", 
    "exitFromQueue", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "isInQueue", 
    "leave", 
    "onArenaJoinFailure", 
    "onDequeued", 
    "onEnqueueError", 
    "onEnqueued", 
    "onKickedFromArena", 
    "onKickedFromQueue", 
    "queue", 
    "request", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_goToEntity", 
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SelectResult(isProcessed, newEntry)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isProcessed", 
    "newEntry"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### fun_random.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### fun_random.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.prb_control.entities.pre_queue.entity.notifyCaller

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### fun_random.gui.prb_control.entities.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- fun_random.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunHiddenVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunProgressions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubModesInfo (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubModesHolder (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubscription (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunSubSystem (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.IFunNotifications (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> fun_random.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomPermissions.canCreateSquad (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint.setExtData (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint.makeDefCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint.select (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntryPoint._FunRandomEntryPoint__abortSelection (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **INHERITS** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__onDesiredSubUpdate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._startListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__onDesiredSubSelection (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._FunRandomScheduler__getSubModeName (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._getController (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._isEventEnded (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._stopListening (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._getResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._checkEventEnding (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._getMessageParams (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomScheduler._hasConfiguredNotification (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint - **INHERITS** -> gui.prb_control.entities.base.squad.entity.SquadEntryPoint (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint._doCreate (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint.setExtData (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint.makeDefCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint._FunRandomSquadEntryPoint__abortSelection (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomSquadEntryPoint.select (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **INHERITS** -> gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher.stop (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher.start (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getValidLevels (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._doDequeue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._createActionsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._exitFromQueueUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._goToQueueUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.queue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.getPermissions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.doSelectAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.leave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._createScheduler (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._doQueue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomEntity._makeQueueCtxByAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> logging (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.prb_control.entities.pre_queue.entity.JoinFunPreQueueModeCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.JoinPreQueueModeCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.JoinFunPreQueueModeCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.JoinFunPreQueueModeCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator._createStateValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomActionsValidator._createVehiclesValidator (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.FunRandomQueueCtx.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity.PRE_QUEUE_JOIN_ERRORS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> fun_random.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- fun_random.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)