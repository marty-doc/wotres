# vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models
- **Objects:** 26
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/common/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "ITemperatureComponentParams", 
    "ITemperatureMechanicState", 
    "ReprInjector", 
    "SERVER_TICK_LENGTH", 
    "TemperatureComponentParams", 
    "TemperatureMechanicState", 
    "absolute_import", 
    "clamp", 
    "division", 
    "last_cached_method", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams.coolingPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.currentTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.temperatureProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams.coolingPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (this, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.currentTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.getTransitionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.temperatureProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.last_cached_method

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.getTransitionKey (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.ITemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)