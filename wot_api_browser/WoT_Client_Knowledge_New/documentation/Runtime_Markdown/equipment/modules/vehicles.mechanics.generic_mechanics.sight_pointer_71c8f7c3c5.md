# vehicles.mechanics.generic_mechanics.sight_pointer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.sight_pointer
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.generic_mechanics.sight_pointer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "IMechanicStatesComponent", 
    "SERVER_TICK_LENGTH", 
    "SightPointerStatesEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createSightPointerStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent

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

### vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.getMechanicState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.statesEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "updateComponentParams"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createEventsDebugger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents.updateComponentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxAngle, minAngle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.generic_mechanics.sight_pointer.createSightPointerStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.sight_pointer - **IMPORTS** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents - **INHERITS** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer - **IMPORTS** -> vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)