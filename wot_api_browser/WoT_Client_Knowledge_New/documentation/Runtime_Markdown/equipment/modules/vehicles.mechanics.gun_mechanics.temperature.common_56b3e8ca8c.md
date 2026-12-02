# vehicles.mechanics.gun_mechanics.temperature.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.common
- **Objects:** 25
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.temperature.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ITemperatureComponentParams", 
    "ITemperatureMechanicState", 
    "SERVER_TICK_LENGTH", 
    "TemperatureComponentParams", 
    "TemperatureMechanicState", 
    "TemperatureStatesEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createTemperatureStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "coolingPerSec", 
    "maxTemperature"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.coolingPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "currentTemperature", 
    "maxTemperature", 
    "state", 
    "temperatureProgress"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.currentTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.temperatureProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "coolingPerSec", 
    "maxTemperature"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.coolingPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_TemperatureMechanicState__getCurrentTemperature", 
    "currentTemperature", 
    "getTransitionKey", 
    "isTransition", 
    "maxTemperature", 
    "state", 
    "temperatureProgress"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (this, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.currentTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.getTransitionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.temperatureProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.createTemperatureStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.getTransitionKey (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.maxTemperature (Runtime property descriptor)