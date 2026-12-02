# grinch.gui.prb_control.entities.pre_queue.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.pre_queue.scheduler
- **Objects:** 23
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.pre_queue.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseScheduler", 
    "GrinchScheduler", 
    "IGrinchController", 
    "absolute_import", 
    "dependency", 
    "g_eventDispatcher", 
    "nextTick"
  ]
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler._GrinchScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController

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

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Resources and Configuration

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking, Timers and Scheduling

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Matchmaker and Matchmaking

### grinch.gui.prb_control.entities.pre_queue.scheduler.g_eventDispatcher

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

### grinch.gui.prb_control.entities.pre_queue.scheduler.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, User Interface, Matchmaker and Matchmaking

## Relationships

- grinch.gui.prb_control.entities.pre_queue.scheduler - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler._GrinchScheduler__update (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.pre_queue.scheduler.BaseScheduler.init (Runtime class dictionary)