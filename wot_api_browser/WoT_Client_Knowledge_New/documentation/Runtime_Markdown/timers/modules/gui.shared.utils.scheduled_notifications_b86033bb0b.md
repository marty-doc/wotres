# gui.shared.utils.scheduled_notifications

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Timers and Scheduling
- **Identifier:** REPL://module/gui.shared.utils.scheduled_notifications
- **Objects:** 30
- **Updated:** 2026-12-02 11:17:33

## Objects

### gui.shared.utils.scheduled_notifications

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/scheduled_notifications.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AcyclicNotifier", 
    "BigWorld", 
    "DeltaNotifier", 
    "Notifiable", 
    "PeriodicNotifier", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "_Notifier", 
    "_logger", 
    "absolute_import", 
    "findFirst", 
    "forEach", 
    "logging", 
    "operator", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.AcyclicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.AcyclicNotifier._onNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.AcyclicNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.DeltaNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.DeltaNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.DeltaNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.Notifiable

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.PeriodicNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.shared.utils.scheduled_notifications.PeriodicNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.PeriodicNotifier"
}

### gui.shared.utils.scheduled_notifications.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.TimerNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.shared.utils.scheduled_notifications.TimerNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications.TimerNotifier"
}

### gui.shared.utils.scheduled_notifications._Notifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Notifier__cancelNotification", 
    "_Notifier__scheduleNextNotification", 
    "_cancelCallback", 
    "_getNextNotificationDelta", 
    "_onNotification", 
    "_registerCallback", 
    "clear", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier._Notifier__cancelNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier._Notifier__scheduleNextNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.scheduled_notifications._Notifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier._onNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier._registerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextNotification, notificationHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.scheduled_notifications._Notifier.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._Notifier.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.scheduled_notifications._Notifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### gui.shared.utils.scheduled_notifications.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.shared.utils.scheduled_notifications.forEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- gui.shared.utils.scheduled_notifications.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.SimpleNotifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications.AcyclicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.AcyclicNotifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier.startNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier.stopNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier.clear (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier._Notifier__cancelNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier._onNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier._Notifier__scheduleNextNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier._registerCallback (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications._Notifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications._Notifier._cancelCallback (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.scheduled_notifications.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.Notifiable - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.Notifiable.startNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.Notifiable.addNotificators (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.Notifiable.clearNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.Notifiable.stopNotification (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.Notifiable - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.Notifiable.addNotificator (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications.DeltaNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.DeltaNotifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.DeltaNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.TimerNotifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.shared.utils.scheduled_notifications - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.scheduled_notifications.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.shared.utils.scheduled_notifications.PeriodicNotifier - **DECLARES_METHOD** -> gui.shared.utils.scheduled_notifications.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)