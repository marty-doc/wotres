# events_containers.common.containers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Events and Handlers
- **Identifier:** REPL://module/events_containers.common.containers
- **Objects:** 26
- **Updated:** 2026-12-02 10:58:56

## Objects

### events_containers.common.containers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/events_containers/common/containers/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerCoreIntegration", 
    "ClientEventsContainerDebugger", 
    "ContainersListener", 
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "absolute_import", 
    "events", 
    "interfaces", 
    "listener"
  ]
}

**Additional Topics:** Equipment and Consumables

### events_containers.common.containers.ClientEventsContainer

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

### events_containers.common.containers.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.ClientEventsContainerCoreIntegration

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

### events_containers.common.containers.ClientEventsContainerCoreIntegration._attachToEventsContainer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainerCoreIntegration"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.ClientEventsContainerDebugger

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

### events_containers.common.containers.ClientEventsContainerDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.ClientEventsContainerDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.ContainersListener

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

### events_containers.common.containers.ContainersListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ContainersListener"
}

### events_containers.common.containers.ContainersListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.ContainersListener"
}

### events_containers.common.containers.IClientEventsContainer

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

### events_containers.common.containers.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### events_containers.common.containers.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables

### events_containers.common.containers.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.IClientEventsContainerListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### events_containers.common.containers.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainerListener"
}

### events_containers.common.containers.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainerListener"
}

### events_containers.common.containers.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "events_containers.common.containers.IClientEventsContainerListener"
}

## Relationships

- events_containers.common.containers.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainer - **DECLARES_PROPERTY** -> events_containers.common.containers.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.ContainersListener - **INHERITS** -> events_handler.EventsHandler (Runtime class __bases__)
- events_containers.common.containers.ContainersListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.common.containers.ContainersListener - **DECLARES_METHOD** -> events_containers.common.containers.ContainersListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.ContainersListener - **DECLARES_METHOD** -> events_containers.common.containers.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.ClientEventsContainerCoreIntegration - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- events_containers.common.containers.ClientEventsContainerCoreIntegration - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainerCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- events_containers.common.containers - **IMPORTS** -> events_containers.common.containers.interfaces (Runtime module namespace reference)
- events_containers.common.containers.ClientEventsContainerDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- events_containers.common.containers.ClientEventsContainerDebugger - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- events_containers.common.containers.ClientEventsContainerDebugger - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.common.containers - **IMPORTS** -> events_containers.common.containers.listener (Runtime module namespace reference)
- events_containers.common.containers.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- events_containers.common.containers.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.common.containers.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- events_containers.common.containers.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- events_containers.common.containers.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- events_containers.common.containers.ClientEventsContainer - **DECLARES_METHOD** -> events_containers.common.containers.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- events_containers.common.containers.ClientEventsContainer - **DECLARES_PROPERTY** -> events_containers.common.containers.ClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers - **IMPORTS** -> events_containers.common.containers.events (Runtime module namespace reference)
- events_containers.common.containers.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.IClientEventsContainerListener - **DECLARES_METHOD** -> events_containers.common.containers.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)