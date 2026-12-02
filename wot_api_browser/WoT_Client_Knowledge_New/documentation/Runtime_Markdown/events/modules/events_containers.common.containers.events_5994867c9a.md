# events_containers.common.containers.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/events_containers.common.containers.events
- **Objects:** 41
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.common.containers.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/common/containers/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerCoreIntegration", 
    "ClientEventsContainerDebugger", 
    "ContainersListener", 
    "EventsContainer", 
    "EventsDebugger", 
    "IClientEventsContainer", 
    "LateEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainerCoreIntegration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainerCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.ClientEventsContainerDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.ClientEventsContainerDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.ClientEventsContainerDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.ContainersListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ContainersListener"
}

### events_containers.common.containers.events.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.ContainersListener"
}

### events_containers.common.containers.events.EventsContainer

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

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.EventsContainer._createContextEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### events_containers.common.containers.events.EventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.EventsContainer._createEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.EventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.EventsContainer._createSynchronousEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.EventsContainer._createUnsafeEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.EventsContainer.attachCoreEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.EventsContainer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.EventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.EventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### events_containers.common.containers.events.EventsDebugger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.EventsDebugger._buildDebugString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.EventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.EventsDebugger._iterEventNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.EventsDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.IClientEventsContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.events.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### events_containers.common.containers.events.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.events.LateEvent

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

### events_containers.common.containers.events.LateEvent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.LateEvent"
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.events.LateEvent.lateAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delegate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.events.LateEvent"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- events_containers.common.containers.events.EventsDebugger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.events.EventsDebugger - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsDebugger._buildDebugString (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsDebugger._shouldHandle (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsDebugger._iterEventNames (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer._createCoreIntegration (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer.attachCoreEvents (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer.clear (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer._createEventsDebugger (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer._createContextEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer._createEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.EventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer - **DECLARES_PROPERTY** -> events_containers.common.containers.events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.events.ClientEventsContainerCoreIntegration - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainerCoreIntegration - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainerCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainerDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> events_containers.common.containers.events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.events.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.events.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer - **DECLARES_PROPERTY** -> events_containers.common.containers.events.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.events.LateEvent - **INHERITS** -> Event.SafeEvent (Runtime class __bases__)
- events_containers.common.containers.events.LateEvent - **DECLARES_METHOD** -> events_containers.common.containers.events.LateEvent.lateAdd (Runtime class dictionary)
- events_containers.common.containers.events.LateEvent - **DECLARES_METHOD** -> events_containers.common.containers.events.LateEvent.clear (Runtime class dictionary)
- events_containers.common.containers.events.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- events_containers.common.containers.events.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.common.containers.events.ContainersListener - **DECLARES_METHOD** -> events_containers.common.containers.events.ContainersListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.events.ContainersListener - **DECLARES_METHOD** -> events_containers.common.containers.events.ContainersListener.lateSubscribeTo (Runtime class dictionary)