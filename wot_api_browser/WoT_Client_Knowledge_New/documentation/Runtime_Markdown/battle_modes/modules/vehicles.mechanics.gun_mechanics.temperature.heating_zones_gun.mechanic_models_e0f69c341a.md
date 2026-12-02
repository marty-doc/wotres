# vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunComponentParams", 
    "HeatingZonesGunMechanicState", 
    "IHeatingZonesGunComponentParams", 
    "IHeatingZonesGunMechanicState", 
    "ReprInjector", 
    "absolute_import", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HEATING_ZONES_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HEATING_ZONES_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HEATING_ZONES_GUN_STATE"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromMechanicParams", 
    "lowZonePercent", 
    "mediumZonePercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams.lowZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams.mediumZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromComponentStatus", 
    "heatingZoneState", 
    "isComfortZone", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, heatingZoneState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.heatingZoneState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.isComfortZone

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromMechanicParams", 
    "lowZonePercent", 
    "mediumZonePercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams.lowZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams.mediumZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromComponentStatus", 
    "heatingZoneState", 
    "isComfortZone"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, heatingZoneState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Maps and Environment

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState.heatingZoneState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState.isComfortZone

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector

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

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HEATING_ZONES_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HEATING_ZONES_GUN_STATE - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.IHeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)