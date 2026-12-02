# vehicles.mechanics.mechanic_states.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_states.mechanic_interfaces
- **Objects:** 27
- **Updated:** 2026-12-02 11:23:30

## Objects

### vehicles.mechanics.mechanic_states.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "IMechanicStatesEventsLogic", 
    "IMechanicStatesListener", 
    "IMechanicStatesListenerLogic", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer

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

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.subscribeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener"
}

**Additional Topics:** Events and Handlers

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEvents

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.processStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.updateMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListener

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling, Vehicles

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListener - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListener - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)