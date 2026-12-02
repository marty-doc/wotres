# vehicles.mechanics.generic_mechanics.wheeled_dash

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.wheeled_dash
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.wheeled_dash

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "IWheeledDashEvents", 
    "IWheeledDashListenerLogic", 
    "WheeledDashMiscEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createWheeledDashMiscEvents", 
    "mechanic_events", 
    "mechanic_interfaces"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashEvents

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic.onImpulseStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.wheeled_dash.createWheeledDashMiscEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic.onImpulseStarted (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash - **IMPORTS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents - **INHERITS** -> events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash - **IMPORTS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashEvents - **INHERITS** -> events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)