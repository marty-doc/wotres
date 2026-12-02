# vehicles.mechanics.mechanic_states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_states
- **Objects:** 27
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_states/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "IMechanicStatesListener", 
    "IMechanicStatesListenerLogic", 
    "MechanicStatesEvents", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createMechanicStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_states.IMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_states.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents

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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__tickState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._isStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.mechanic_states.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.createMechanicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.mechanic_states - **IMPORTS** -> vehicles.mechanics.mechanic_states.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesListener - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.mechanic_states - **IMPORTS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesComponent - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_states.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.IMechanicStatesComponent - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)