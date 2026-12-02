# gui.prb_control.entities.winback.pre_queue.entity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/gui.prb_control.entities.winback.pre_queue.entity
- **Objects:** 86
- **Updated:** 2026-12-02 11:15:38

## Objects

### gui.prb_control.entities.winback.pre_queue.entity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/winback/pre_queue/entity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "BigWorld", 
    "FUNCTIONAL_FLAG", 
    "LOG_CURRENT_EXCEPTION", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueEntryPoint", 
    "PreQueueSubscriber", 
    "QUEUE_TYPE", 
    "SelectResult", 
    "SoftException", 
    "WinbackEntity", 
    "WinbackEntryPoint", 
    "WinbackModeQueueCtx", 
    "WinbackPermissions", 
    "_logger", 
    "g_currentVehicle", 
    "g_eventDispatcher", 
    "logging", 
    "prequeue_storage_getter", 
    "vehicleAmmoCheck"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._clearCustomsStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._getUnsuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._getVehiclesCustomStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.FUNCTIONAL_FLAG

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.winback.pre_queue.entity.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity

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

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint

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

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint._goToEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.makeDefCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber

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

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.QUEUE_TYPE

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

### gui.prb_control.entities.winback.pre_queue.entity.SelectResult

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

### gui.prb_control.entities.winback.pre_queue.entity.SelectResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.SelectResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SelectResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.SelectResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SelectResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.SelectResult.isProcessed

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.SelectResult.newEntry

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.SelectResult"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.SoftException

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "forceRandomLeave", 
    "getPermissions", 
    "init", 
    "onEnqueued", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.forceRandomLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackEntryPoint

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

### gui.prb_control.entities.winback.pre_queue.entity.WinbackModeQueueCtx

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.WinbackModeQueueCtx.getVehicleInventoryID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackModeQueueCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "canCreateSquad", 
    "hasSquadArrow"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions.canCreateSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions.hasSquadArrow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prb_control.entities.winback.pre_queue.entity.g_currentVehicle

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

### gui.prb_control.entities.winback.pre_queue.entity.g_eventDispatcher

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

### gui.prb_control.entities.winback.pre_queue.entity.prequeue_storage_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.storages.storage_getter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.prb_control.entities.winback.pre_queue.entity.vehicleAmmoCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

## Relationships

- gui.prb_control.entities.winback.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.winback.pre_queue.entity.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint - **INHERITS** -> gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint._goToEntity (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions - **INHERITS** -> gui.prb_control.entities.base.pre_queue.permissions.PreQueuePermissions (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackModeQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx.QueueCtx (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackModeQueueCtx - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackModeQueueCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.SelectResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.SelectResult._make (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.winback.pre_queue.entity.SelectResult.isProcessed (Runtime property descriptor)
- gui.prb_control.entities.winback.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.SelectResult._replace (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.SelectResult - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.SelectResult._asdict (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.SelectResult - **DECLARES_PROPERTY** -> gui.prb_control.entities.winback.pre_queue.entity.SelectResult.newEntry (Runtime property descriptor)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber.subscribe (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueSubscriber.unsubscribe (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._update (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.forceRandomLeave (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.queue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.init (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.entities.winback.pre_queue.entity.WinbackEntity._doQueue (Runtime class dictionary)
- gui.prb_control.entities.winback.pre_queue.entity.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.winback.pre_queue.entity - **IMPORTS** -> BigWorld (Runtime module namespace reference)