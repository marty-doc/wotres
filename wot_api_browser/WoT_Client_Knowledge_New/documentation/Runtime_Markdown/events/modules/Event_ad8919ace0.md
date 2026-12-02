# Event

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/Event
- **Objects:** 36
- **Updated:** 2026-12-02 10:56:50

## Objects

### Event

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Event.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ContextEvent", 
    "Event", 
    "EventCallback", 
    "EventManager", 
    "EventsSubscriber", 
    "Handler", 
    "LOG_CURRENT_EXCEPTION", 
    "LateEvent", 
    "SafeEvent", 
    "SuspendedEvent", 
    "SuspendedEventManager", 
    "WeakMethodProxy", 
    "absolute_import", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.ContextEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ContextEvent__allContexts", 
    "clear", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### Event.ContextEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.ContextEvent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### Event.ContextEvent.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.ContextEvent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### Event.ContextEvent.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.ContextEvent"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### Event.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.Event"
}

**Additional Topics:** Equipment and Consumables

### Event.EventCallback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_callback", 
    "callback", 
    "event"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### Event.EventCallback.callback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventCallback"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### Event.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Event.EventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.EventsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.EventsSubscriber.addCallbackOnUnsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventsSubscriber"
}

### Event.EventsSubscriber.subscribeToContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventsSubscriber"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### Event.EventsSubscriber.subscribeToEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventsSubscriber"
}

**Additional Topics:** Equipment and Consumables

### Event.EventsSubscriber.unsubscribeFromAllEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.EventsSubscriber"
}

**Additional Topics:** Equipment and Consumables

### Event.Handler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Handler__delegate", 
    "clear", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.Handler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.Handler"
}

**Additional Topics:** Equipment and Consumables

### Event.Handler.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.Handler"
}

**Additional Topics:** Equipment and Consumables

### Event.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### Event.LateEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_LateEvent__lateCallback", 
    "clear", 
    "lateAdd"
  ], 
  "bases": [
    "Event.SafeEvent"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.LateEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.LateEvent"
}

**Additional Topics:** Equipment and Consumables

### Event.LateEvent.lateAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.LateEvent"
}

**Additional Topics:** Equipment and Consumables

### Event.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SuspendedEvent__manager", 
    "clear"
  ], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.SuspendedEvent"
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SuspendedEventManager__isSuspended", 
    "_SuspendedEventManager__suspendedEvents", 
    "clear", 
    "isSuspended", 
    "resume", 
    "suspend", 
    "suspendEvent"
  ], 
  "bases": [
    "Event.EventManager"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.SuspendedEventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEventManager.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.SuspendedEventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEventManager.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.SuspendedEventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEventManager.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.SuspendedEventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.SuspendedEventManager.suspendEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, e, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Event.SuspendedEventManager"
}

**Additional Topics:** Equipment and Consumables

### Event.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### Event.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- Event.SuspendedEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- Event.SuspendedEvent - **DECLARES_METHOD** -> Event.SuspendedEvent.clear (Runtime class dictionary)
- Event.EventsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Event.EventsSubscriber - **DECLARES_METHOD** -> Event.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- Event.EventsSubscriber - **DECLARES_METHOD** -> Event.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- Event.EventsSubscriber - **DECLARES_METHOD** -> Event.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- Event.EventsSubscriber - **DECLARES_METHOD** -> Event.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- Event.EventCallback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Event.EventCallback - **DECLARES_METHOD** -> Event.EventCallback.callback (Runtime class dictionary)
- Event.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Event.EventManager - **DECLARES_PROPERTY** -> Event.EventManager.hasAnyListener (Runtime property descriptor)
- Event.EventManager - **DECLARES_METHOD** -> Event.EventManager.clear (Runtime class dictionary)
- Event.EventManager - **DECLARES_METHOD** -> Event.EventManager.register (Runtime class dictionary)
- Event.Handler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Event.Handler - **DECLARES_METHOD** -> Event.Handler.set (Runtime class dictionary)
- Event.Handler - **DECLARES_METHOD** -> Event.Handler.clear (Runtime class dictionary)
- Event.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- Event.LateEvent - **INHERITS** -> Event.SafeEvent (Runtime class __bases__)
- Event.LateEvent - **DECLARES_METHOD** -> Event.LateEvent.lateAdd (Runtime class dictionary)
- Event.LateEvent - **DECLARES_METHOD** -> Event.LateEvent.clear (Runtime class dictionary)
- Event.ContextEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Event.ContextEvent - **DECLARES_METHOD** -> Event.ContextEvent.subscribe (Runtime class dictionary)
- Event.ContextEvent - **DECLARES_METHOD** -> Event.ContextEvent.unsubscribe (Runtime class dictionary)
- Event.ContextEvent - **DECLARES_METHOD** -> Event.ContextEvent.clear (Runtime class dictionary)
- Event.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Event.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- Event.Event - **DECLARES_METHOD** -> Event.Event.clear (Runtime class dictionary)
- Event.SuspendedEventManager - **INHERITS** -> Event.EventManager (Runtime class __bases__)
- Event.SuspendedEventManager - **DECLARES_METHOD** -> Event.SuspendedEventManager.suspendEvent (Runtime class dictionary)
- Event.SuspendedEventManager - **DECLARES_METHOD** -> Event.SuspendedEventManager.suspend (Runtime class dictionary)
- Event.SuspendedEventManager - **DECLARES_METHOD** -> Event.SuspendedEventManager.resume (Runtime class dictionary)
- Event.SuspendedEventManager - **DECLARES_METHOD** -> Event.SuspendedEventManager.clear (Runtime class dictionary)
- Event.SuspendedEventManager - **DECLARES_METHOD** -> Event.SuspendedEventManager.isSuspended (Runtime class dictionary)