# gui.impl.lobby.container_views.base.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.container_views.base.events
- **Objects:** 34
- **Updated:** 2026-12-02 11:11:14

## Objects

### gui.impl.lobby.container_views.base.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/container_views/base/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ComponentEventsBase", 
    "ComponentEventsDebugger", 
    "ContainerLifecycleEvents", 
    "ContainerLifecycleEventsDebugger", 
    "Event", 
    "EventsContainer", 
    "EventsDebugger", 
    "EventsProviderSourceProxy", 
    "LOG_DEBUG_DEV", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.ComponentEventsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.container_views.base.events.ComponentEventsBase.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
}

### gui.impl.lobby.container_views.base.events.ComponentEventsBase.events

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
}

### gui.impl.lobby.container_views.base.events.ComponentEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDebugPrefix"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger"
  ]
}

### gui.impl.lobby.container_views.base.events.ComponentEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ComponentEventsDebugger"
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.events

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDebugPrefix", 
    "_logEvent"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._logEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer._createContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.container_views.base.events.EventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer._createEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsContainer._createSynchronousEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer._createUnsafeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer.attachCoreEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsDebugger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsDebugger._buildDebugString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsDebugger._iterEventNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy._proxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.container_views.base.events.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### gui.impl.lobby.container_views.base.events.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- gui.impl.lobby.container_views.base.events.EventsDebugger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.EventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsDebugger._buildDebugString (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsDebugger._shouldHandle (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsDebugger._iterEventNames (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer._createCoreIntegration (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer.attachCoreEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer.clear (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer._createEventsDebugger (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer._createContextEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer.destroy (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer._createEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsContainer.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._logEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._getDebugPrefix (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy._proxy (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ComponentEventsDebugger - **INHERITS** -> gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ComponentEventsDebugger - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ComponentEventsBase - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ComponentEventsBase - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.ComponentEventsBase.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.Event - **DECLARES_METHOD** -> gui.impl.lobby.container_views.base.events.Event.clear (Runtime class dictionary)