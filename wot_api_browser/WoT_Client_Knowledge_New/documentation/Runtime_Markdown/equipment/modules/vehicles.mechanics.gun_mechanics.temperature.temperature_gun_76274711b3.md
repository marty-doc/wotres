# vehicles.mechanics.gun_mechanics.temperature.temperature_gun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.temperature_gun
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "DEFAULT_TEMPERATURE_COMPONENT_PARAMS", 
    "DEFAULT_TEMPERATURE_MECHANIC_STATE", 
    "ITemperatureGunComponentParams", 
    "ITemperatureGunMechanicState", 
    "TEMPERATURE_GUN_STATE", 
    "TemperatureGunAmmoState", 
    "TemperatureGunComponentParams", 
    "TemperatureGunMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.DEFAULT_TEMPERATURE_COMPONENT_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_TemperatureGunComponentParams__coolingDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__maxTemperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__coolingPerSec", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.DEFAULT_TEMPERATURE_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_isStaticTemperature", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_temperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_updateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_directionFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_coolingSpeed", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_thermalStateID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TEMPERATURE_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COOLING_DELAY", 
    "COOLING_STATES", 
    "STATIC_STATES"
  ], 
  "bases": [
    "constants.TEMPERATURE_MECHANIC_STATE"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "mechanicState"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState.mechanicState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "coolingDelay", 
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.coolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "getCoolingTime"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.getCoolingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetTemperature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState"
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState.mechanicState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TEMPERATURE_GUN_STATE - **INHERITS** -> constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState (Instance found in module global namespace)