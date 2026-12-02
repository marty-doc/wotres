# last_stand.gui.prb_control.entities.squad.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities.squad.scheduler
- **Objects:** 11
- **Updated:** 2026-12-02 11:21:14

## Objects

### last_stand.gui.prb_control.entities.squad.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "LastStandBattleScheduler", 
    "LastStandSquadScheduler", 
    "absolute_import", 
    "nextTick"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LastStandBattleScheduler__onEventDisabled", 
    "_LastStandBattleScheduler__onSettingsUpdate", 
    "_doLeave", 
    "_showRandomHangar", 
    "fini", 
    "init", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._showRandomHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler"
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_doLeave"
  ], 
  "bases": [
    "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler._doLeave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### last_stand.gui.prb_control.entities.squad.scheduler.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, User Interface

## Relationships

- last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler - **INHERITS** -> last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **INHERITS** -> gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._showRandomHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler - **DECLARES_METHOD** -> last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._doLeave (Runtime class dictionary)