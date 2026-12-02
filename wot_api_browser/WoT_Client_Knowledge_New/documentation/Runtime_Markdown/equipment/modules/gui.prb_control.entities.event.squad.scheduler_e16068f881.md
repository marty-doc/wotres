# gui.prb_control.entities.event.squad.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.event.squad.scheduler
- **Objects:** 14
- **Updated:** 2026-12-02 11:15:23

## Objects

### gui.prb_control.entities.event.squad.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/event/squad/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "EventScheduler", 
    "EventSquadScheduler", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "adisp_process", 
    "prbDispatcherProperty"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventScheduler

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

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doLeave", 
    "_doSelect", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration, Timers and Scheduling

### gui.prb_control.entities.event.squad.scheduler.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

## Relationships

- gui.prb_control.entities.event.squad.scheduler.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.scheduler.EventScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__show (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.scheduler.EventScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler - **INHERITS** -> gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doSelect (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doLeave (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler - **DECLARES_PROPERTY** -> gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler.prbDispatcher (Runtime property descriptor)