# vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IWheeledDashEvents", 
    "IWheeledDashEventsLogic", 
    "IWheeledDashListenerLogic", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.attachCFGEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.debugEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.hasListeners

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.lateSubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic.onImpulseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashListenerLogic.onImpulseStarted (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)