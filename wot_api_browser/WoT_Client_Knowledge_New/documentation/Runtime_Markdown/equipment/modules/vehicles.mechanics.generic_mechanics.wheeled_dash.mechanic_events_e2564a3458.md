# vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/mechanic_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerDebugger", 
    "IWheeledDashEventsLogic", 
    "WheeledDashMiscEvents", 
    "WheeledDashMiscEventsDebugger", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._shouldHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.IWheeledDashEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "onImpulseStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createEventsDebugger"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.IWheeledDashEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger - **INHERITS** -> events_debugger.EventsDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)