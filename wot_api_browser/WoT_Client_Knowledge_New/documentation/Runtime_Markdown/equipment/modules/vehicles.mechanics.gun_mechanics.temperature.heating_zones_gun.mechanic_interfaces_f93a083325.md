# vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IHeatingZonesGunComponentParams", 
    "IHeatingZonesGunMechanicState", 
    "IMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams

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

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.lowZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.mediumZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState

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

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, heatingZoneState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.heatingZoneState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.isComfortZone

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState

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

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)