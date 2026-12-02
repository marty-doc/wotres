# gui.periodic_battles.prb_control.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.periodic_battles.prb_control.scheduler
- **Objects:** 27
- **Updated:** 2026-12-02 11:14:47

## Objects

### gui.periodic_battles.prb_control.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/periodic_battles/prb_control/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseScheduler", 
    "BigWorld", 
    "LeavePreQueueCtx", 
    "PeriodicScheduler", 
    "PrimeTimeStatus", 
    "SystemMessages", 
    "backport", 
    "first", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.BaseScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.BaseScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.BaseScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx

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

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx"
}

**Additional Topics:** Timers and Scheduling, Client-Server Communication, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PeriodicScheduler__show", 
    "_checkControllerLeave", 
    "_checkEventEnding", 
    "_checkLeave", 
    "_doLeave", 
    "_getController", 
    "_getMessageParams", 
    "_getPrimeTimeStatus", 
    "_getResRoot", 
    "_hasConfiguredNotification", 
    "_initScheduler", 
    "_isEventEnded", 
    "_startListening", 
    "_stopListening", 
    "_updateScheduler", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._PeriodicScheduler__show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkControllerLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkEventEnding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, Events and Handlers, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkLeave

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Entities and Components, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getMessageParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._hasConfiguredNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface, Resources and Configuration

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._initScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._isEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, Events and Handlers, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._updateScheduler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.periodic_battles.prb_control.scheduler.PeriodicScheduler"
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, User Interface

### gui.periodic_battles.prb_control.scheduler.g_eventDispatcher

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

**Additional Topics:** Timers and Scheduling, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.periodic_battles.prb_control.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getPrimeTimeStatus (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkLeave (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._isEventEnded (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.fini (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._updateScheduler (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkControllerLeave (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._checkEventEnding (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._hasConfiguredNotification (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._startListening (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getController (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler.init (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._initScheduler (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._stopListening (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._doLeave (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getResRoot (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._getMessageParams (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.PeriodicScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.PeriodicScheduler._PeriodicScheduler__show (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx - **INHERITS** -> gui.prb_control.entities.base.pre_queue.ctx._PreQueueRequestCtx (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.LeavePreQueueCtx.getRequestType (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.periodic_battles.prb_control.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.periodic_battles.prb_control.scheduler - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.periodic_battles.prb_control.scheduler - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.periodic_battles.prb_control.scheduler.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.periodic_battles.prb_control.scheduler - **IMPORTS** -> BigWorld (Runtime module namespace reference)