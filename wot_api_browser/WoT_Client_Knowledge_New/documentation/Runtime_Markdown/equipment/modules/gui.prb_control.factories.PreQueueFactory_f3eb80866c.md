# gui.prb_control.factories.PreQueueFactory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.factories.PreQueueFactory
- **Objects:** 158
- **Updated:** 2026-12-02 11:15:41

## Objects

### gui.prb_control.factories.PreQueueFactory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/factories/PreQueueFactory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "EventBattleEntity", 
    "EventBattleEntryPoint", 
    "FunctionalState", 
    "LOG_ERROR", 
    "LeavePreQueueCtx", 
    "MapboxEntity", 
    "MapboxEntryPoint", 
    "MapsTrainingEntity", 
    "MapsTrainingEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PreQueueEntity", 
    "PreQueueFactory", 
    "QUEUE_TYPE", 
    "RECENT_PRB_STORAGE", 
    "RandomEntity", 
    "RandomEntryPoint", 
    "RankedEntity", 
    "RankedEntryPoint", 
    "WinbackEntity", 
    "WinbackEntryPoint", 
    "_FLAG", 
    "collectEntryPoint", 
    "collectQueueEntity", 
    "prb_getters", 
    "prequeue_storage_getter", 
    "registerEntryPoint", 
    "registerQueueEntity", 
    "storage_getter"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.CTRL_ENTITY_TYPE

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

### gui.prb_control.factories.PreQueueFactory.ControlFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntityByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entityType, available, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entryType, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.ControlFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.ControlFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBattleEntity__eventBattlesCtrl", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.EventBattleEntity"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.prb_control.factories.PreQueueFactory.EventBattleEntryPoint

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.prb_control.factories.PreQueueFactory.FunctionalState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.doLeaveToAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInLegacy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInPreQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInSpecialPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isInUnit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isNavigationDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isQueueSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.FunctionalState.isReadyActionSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.FunctionalState"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx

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

### gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.prb_control.factories.PreQueueFactory.MapboxEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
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
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MapboxEntryPoint__mapboxController", 
    "_getFilterStates", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint._getFilterStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint.select

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_QUEUE_TIMEOUT_MSG_KEY", 
    "_createActionsValidator", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_isNeedToShowSystemMessage", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "getPermissions", 
    "init", 
    "leave", 
    "mapsTrainingController"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.MapsTrainingEntryPoint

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._isNeedToShowSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity._validateParentControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.dequeue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.exitFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getConfirmDialogMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** User Interface, BigWorld Engine, Entities and Components, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getRequestCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.hasLockedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onArenaJoinFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueueError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, errorCode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.queue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.request

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.PreQueueEntity.showGUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_PreQueueFactory__createByQueueType", 
    "_PreQueueFactory__createDefaultEntity", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createByQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createDefaultEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntryByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createLeaveCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createStateEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.PreQueueFactory"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.QUEUE_TYPE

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RECENT_PRB_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recentPrbStorage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "doSelectAction", 
    "fini", 
    "init", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RandomEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RandomEntryPoint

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RankedEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_RankedEntity__processWelcome", 
    "_RankedEntity__rankedController", 
    "_RankedEntity__settingsCore", 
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
    "invalidate", 
    "leave", 
    "queue"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._RankedEntity__processWelcome

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._createActionsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._createScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.leave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntity"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.factories.PreQueueFactory.RankedEntryPoint

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RES_ROOT", 
    "_controller"
  ], 
  "bases": [
    "gui.periodic_battles.prb_control.entity.PeriodicEntryPoint"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.RankedEntryPoint._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.RankedEntryPoint"
}

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity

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

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._doDequeue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._doQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._exitFromQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._goToQueueUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity._makeQueueCtxByAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.doSelectAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.fini

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.forceRandomLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.getPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntity.queue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.factories.PreQueueFactory.WinbackEntity"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.WinbackEntryPoint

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory._FLAG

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

### gui.prb_control.factories.PreQueueFactory.collectEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.collectQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.prequeue_storage_getter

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.registerEntryPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionName, entryPointCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.registerQueueEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, queueCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.factories.PreQueueFactory.storage_getter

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

## Relationships

- gui.prb_control.factories.PreQueueFactory._FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.prequeue_storage_getter - **INHERITS** -> gui.prb_control.storages.storage_getter (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RandomEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.invalidate (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._RankedEntity__processWelcome (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RankedEntryPoint - **INHERITS** -> gui.periodic_battles.prb_control.entity.PeriodicEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.RankedEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.RankedEntryPoint._RES_ROOT (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.WinbackEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapsTrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.forceRandomLeave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.WinbackEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.WinbackEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.factories.PreQueueFactory.storage_getter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **INHERITS** -> gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createByQueueType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueFactory._PreQueueFactory__createDefaultEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapsTrainingEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.FunctionalState - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.ControlFactory - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint._getFilterStates (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntryPoint.select (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.BasePreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **INHERITS** -> gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.dequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromArena (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._validateParentControl (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueueError (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onEnqueued (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.request (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.showGUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity._isNeedToShowSystemMessage (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.PreQueueEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.PreQueueEntity.onDequeued (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.EventBattleEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.EventBattleEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._doDequeue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._exitFromQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._goToQueueUI (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity.queue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity.init (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._doQueue (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.MapboxEntity - **DECLARES_METHOD** -> gui.prb_control.factories.PreQueueFactory.MapboxEntity._makeQueueCtxByAction (Runtime class dictionary)
- gui.prb_control.factories.PreQueueFactory.RandomEntryPoint - **INHERITS** -> gui.prb_control.entities.base.pre_queue.entity.PreQueueEntryPoint (Runtime class __bases__)