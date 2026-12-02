# grinch.gui.prb_control.entities.squad.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.gui.prb_control.entities.squad.scheduler
- **Objects:** 21
- **Updated:** 2026-12-02 11:00:31

## Objects

### grinch.gui.prb_control.entities.squad.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/prb_control/entities/squad/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GrinchScheduler", 
    "GrinchSquadScheduler", 
    "IGrinchController", 
    "absolute_import", 
    "dependency", 
    "nextTick"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler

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

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._GrinchScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_GrinchSquadScheduler__grinchCtrl", 
    "_doLeave"
  ], 
  "bases": [
    "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController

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

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Timers and Scheduling

### grinch.gui.prb_control.entities.squad.scheduler.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, User Interface

## Relationships

- grinch.gui.prb_control.entities.squad.scheduler - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler - **INHERITS** -> grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._GrinchScheduler__update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler - **DECLARES_METHOD** -> grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.init (Runtime class dictionary)