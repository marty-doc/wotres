# grinch.gui.prb_control.entities.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.pre_queue.entity
- **Objects:** 99
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "GrinchActionsValidator", 
    "GrinchEntity", 
    "GrinchEntryPoint", 
    "GrinchPermissions", 
    "GrinchQueueCtx", 
    "GrinchScheduler", 
    "IGrinchController", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "SELECTOR_BATTLE_TYPES", 
    "SelectResult", 
    "absolute_import", 
    "canSelectPrbEntity", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "selectorUtils", 
    "showHangar", 
    "storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator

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

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createStateValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createVehiclesValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_GrinchEntity__grinchCtrl", 
    "_accountComponent", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "canInvite", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init", 
    "storage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._accountComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.canInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canCreateSquad", 
    "grinchCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getVehicleInventoryID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.ctx.QueueCtx"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchScheduler__grinchCtrl", 
    "_GrinchScheduler__update", 
    "_doLeave", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._GrinchScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity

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

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint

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

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber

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

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult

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

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.canSelectPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.entity.g_currentVehicle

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

### grinch.gui.prb_control.entities.pre_queue.entity.g_eventDispatcher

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

### grinch.gui.prb_control.entities.pre_queue.entity.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### grinch.gui.prb_control.entities.pre_queue.entity.storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- grinch.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- grinch.gui.prb_control.entities.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.getPermissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.doSelectAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._accountComponent (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.canInvite (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._doDequeue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._exitFromQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._makeQueueCtxByAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._goToHangar (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntity._createScheduler (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._GrinchScheduler__update (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchScheduler.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchPermissions.canCreateSquad (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator - **INHERITS** -> gui.prb_control.entities.base.pre_queue.actions_validator.PreQueueActionsValidator (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createStateValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.GrinchActionsValidator._createVehiclesValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)