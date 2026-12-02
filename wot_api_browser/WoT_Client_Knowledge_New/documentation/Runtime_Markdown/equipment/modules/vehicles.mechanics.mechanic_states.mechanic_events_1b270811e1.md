# vehicles.mechanics.mechanic_states.mechanic_events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_states.mechanic_events
- **Objects:** 24
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_states.mechanic_events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainer", 
    "IMechanicStatesEventsLogic", 
    "MechanicStatesEvents", 
    "MechanicStatesEventsDebugger", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger._getDebugPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer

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

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createLateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lateCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createTimeIntervalEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition", 
    "processStatePrepared", 
    "updateMechanicState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_MechanicStatesEvents__lateStateObservation", 
    "_MechanicStatesEvents__lateStatePrepared", 
    "_MechanicStatesEvents__tickState", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_isStateTransition", 
    "destroy", 
    "lateSubscribe", 
    "processStatePrepared", 
    "updateMechanicState"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._isStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEventsDebugger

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
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

## Relationships

- vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEventsDebugger - **INHERITS** -> events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **INHERITS** -> events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.mechanic_events - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.processStatePrepared (Runtime class dictionary)