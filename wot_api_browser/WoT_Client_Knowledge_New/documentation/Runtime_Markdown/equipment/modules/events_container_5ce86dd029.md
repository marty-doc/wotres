# events_container

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/events_container
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_container

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/events_container.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ContextEvent", 
    "Event", 
    "EventManager", 
    "EventsContainer", 
    "EventsDebugger", 
    "SafeEvent", 
    "SynchronousEvent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers

### events_container.ContextEvent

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

**Additional Topics:** Events and Handlers, Localization and Text

### events_container.ContextEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.ContextEvent"
}

**Additional Topics:** Events and Handlers, Localization and Text

### events_container.ContextEvent.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate, *contextIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.ContextEvent"
}

**Additional Topics:** Events and Handlers, Localization and Text

### events_container.ContextEvent.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.ContextEvent"
}

**Additional Topics:** Events and Handlers, Localization and Text

### events_container.Event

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

**Additional Topics:** Events and Handlers

### events_container.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.Event"
}

**Additional Topics:** Events and Handlers

### events_container.EventManager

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

**Additional Topics:** Events and Handlers

### events_container.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventManager"
}

**Additional Topics:** Events and Handlers

### events_container.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_container.EventManager"
}

**Additional Topics:** Events and Handlers

### events_container.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventManager"
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_coreIntegration", 
    "_createContextEvent", 
    "_createCoreIntegration", 
    "_createEvent", 
    "_createEventsDebugger", 
    "_createSynchronousEvent", 
    "_createUnsafeEvent", 
    "_debugger", 
    "_eventManager", 
    "attachCoreEvents", 
    "clear", 
    "debugEvents", 
    "destroy", 
    "onEventsContainerDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer._createContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers, Localization and Text

### events_container.EventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer._createEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.EventsContainer._createSynchronousEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### events_container.EventsContainer._createUnsafeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer.attachCoreEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers

### events_container.EventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.EventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsContainer"
}

**Additional Topics:** Damage and Destruction, Events and Handlers

### events_container.EventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_buildDebugString", 
    "_getDebugPrefix", 
    "_iterEventNames", 
    "_shouldHandle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.EventsDebugger._buildDebugString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.EventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.EventsDebugger._iterEventNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.EventsDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_container.EventsDebugger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics

### events_container.SafeEvent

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

**Additional Topics:** Events and Handlers

### events_container.SynchronousEvent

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

**Additional Topics:** Client-Server Communication, Events and Handlers

## Relationships

- events_container.EventsDebugger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_container.EventsDebugger - **DECLARES_METHOD** -> events_container.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_container.EventsDebugger - **DECLARES_METHOD** -> events_container.EventsDebugger._buildDebugString (Runtime class dictionary)
- events_container.EventsDebugger - **DECLARES_METHOD** -> events_container.EventsDebugger._shouldHandle (Runtime class dictionary)
- events_container.EventsDebugger - **DECLARES_METHOD** -> events_container.EventsDebugger._iterEventNames (Runtime class dictionary)
- events_container.EventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer._createCoreIntegration (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer.attachCoreEvents (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer.clear (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer._createEventsDebugger (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer._createContextEvent (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer.destroy (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer._createEvent (Runtime class dictionary)
- events_container.EventsContainer - **DECLARES_METHOD** -> events_container.EventsContainer.debugEvents (Runtime class dictionary)
- events_container.SynchronousEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- events_container.ContextEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_container.ContextEvent - **DECLARES_METHOD** -> events_container.ContextEvent.subscribe (Runtime class dictionary)
- events_container.ContextEvent - **DECLARES_METHOD** -> events_container.ContextEvent.unsubscribe (Runtime class dictionary)
- events_container.ContextEvent - **DECLARES_METHOD** -> events_container.ContextEvent.clear (Runtime class dictionary)
- events_container.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_container.EventManager - **DECLARES_PROPERTY** -> events_container.EventManager.hasAnyListener (Runtime property descriptor)
- events_container.EventManager - **DECLARES_METHOD** -> events_container.EventManager.clear (Runtime class dictionary)
- events_container.EventManager - **DECLARES_METHOD** -> events_container.EventManager.register (Runtime class dictionary)
- events_container.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- events_container - **IMPORTS** -> typing (Runtime module namespace reference)
- events_container.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- events_container.Event - **DECLARES_METHOD** -> events_container.Event.clear (Runtime class dictionary)