# vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models
- **Objects:** 39
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DefaultComponentAmmoState", 
    "ITemperatureGunComponentParamsLogic", 
    "ITemperatureGunMechanicStateLogic", 
    "ReprInjector", 
    "TEMPERATURE_GUN_STATE", 
    "TemperatureComponentParams", 
    "TemperatureGunAmmoState", 
    "TemperatureGunComponentParams", 
    "TemperatureGunMechanicState", 
    "TemperatureMechanicState", 
    "absolute_import", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "coolingDelay", 
    "fromMechanicParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.coolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic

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
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.getCoolingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetTemperature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TEMPERATURE_GUN_STATE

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.coolingPerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState.mechanicState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.coolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.getCoolingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetTemperature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (this, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.currentTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.getTransitionKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.maxTemperature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.temperatureProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState.mechanicState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TEMPERATURE_GUN_STATE - **INHERITS** -> constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.getTransitionKey (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)