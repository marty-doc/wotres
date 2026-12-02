# gui.prb_control.entities.event.pre_queue.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.event.pre_queue.scheduler
- **Objects:** 16
- **Updated:** 2026-12-02 11:15:22

## Objects

### gui.prb_control.entities.event.pre_queue.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/event/pre_queue/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseScheduler", 
    "EventScheduler", 
    "IEventBattlesController", 
    "PrimeTimeStatus", 
    "dependency", 
    "g_eventDispatcher"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler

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

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventScheduler__eventBattlesCtrl", 
    "_EventScheduler__show", 
    "_EventScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getConfig", 
    "isAvailable", 
    "isEnabled", 
    "isFrozen", 
    "onPrimeTimeStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Events and Handlers

### gui.prb_control.entities.event.pre_queue.scheduler.PrimeTimeStatus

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

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### gui.prb_control.entities.event.pre_queue.scheduler.g_eventDispatcher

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

**Additional Topics:** Events and Handlers, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

## Relationships

- gui.prb_control.entities.event.pre_queue.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.event.pre_queue.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__show (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler._EventScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.getConfig (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isAvailable (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isEnabled (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController - **DECLARES_METHOD** -> gui.prb_control.entities.event.pre_queue.scheduler.IEventBattlesController.isFrozen (Runtime class dictionary)
- gui.prb_control.entities.event.pre_queue.scheduler.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)