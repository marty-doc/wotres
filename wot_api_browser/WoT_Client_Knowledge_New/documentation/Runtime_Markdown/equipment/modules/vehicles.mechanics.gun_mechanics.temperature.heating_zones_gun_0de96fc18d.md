# vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun
- **Objects:** 22
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_HEATING_ZONES_COMPONENT_PARAMS", 
    "DEFAULT_HEATING_ZONES_MECHANIC_STATE", 
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunComponentParams", 
    "HeatingZonesGunMechanicState", 
    "IHeatingZonesGunComponentParams", 
    "IHeatingZonesGunMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.DEFAULT_HEATING_ZONES_COMPONENT_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunComponentParams__mediumZonePercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_HeatingZonesGunComponentParams__lowZonePercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.DEFAULT_HEATING_ZONES_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunMechanicState__heatingZoneState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_HeatingZonesGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE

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

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams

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

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.lowZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.mediumZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState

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

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, heatingZoneState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.heatingZoneState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isComfortZone

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams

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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.lowZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.mediumZonePercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, heatingZoneState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.heatingZoneState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.isComfortZone

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState"
}

**Additional Topics:** Maps and Environment, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)