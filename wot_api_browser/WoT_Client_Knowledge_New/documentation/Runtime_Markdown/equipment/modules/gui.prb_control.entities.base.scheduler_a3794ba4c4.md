# gui.prb_control.entities.base.scheduler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.entities.base.scheduler
- **Objects:** 10
- **Updated:** 2026-12-02 11:15:11

## Objects

### gui.prb_control.entities.base.scheduler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/entities/base/scheduler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseScheduler", 
    "Notifiable", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.BaseScheduler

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

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.BaseScheduler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.BaseScheduler.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.BaseScheduler"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling

### gui.prb_control.entities.base.scheduler.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.entities.base.scheduler.Notifiable"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling

## Relationships

- gui.prb_control.entities.base.scheduler - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.prb_control.entities.base.scheduler.BaseScheduler - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.prb_control.entities.base.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.BaseScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.BaseScheduler - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.BaseScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.scheduler.Notifiable - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.Notifiable.startNotification (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.Notifiable.addNotificators (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.Notifiable.clearNotification (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.Notifiable.stopNotification (Runtime class dictionary)
- gui.prb_control.entities.base.scheduler.Notifiable - **DECLARES_METHOD** -> gui.prb_control.entities.base.scheduler.Notifiable.addNotificator (Runtime class dictionary)