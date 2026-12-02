# vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models
- **Objects:** 55
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "IPropellantGunComponentParams", 
    "IPropellantGunMechanicState", 
    "PROPELLANT_GUN_STATE", 
    "PropellantGunComponentParams", 
    "PropellantGunMechanicState", 
    "ReprInjector", 
    "absolute_import", 
    "division", 
    "lerp", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "chargePerSec", 
    "dischargePerSec", 
    "forbiddenShells", 
    "fromMechanicParams", 
    "maxCharge", 
    "maxOvercharge", 
    "stages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.chargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.dischargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.forbiddenShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.stages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "currentCharge", 
    "currentStage", 
    "currentThreshold", 
    "fromComponentStatus", 
    "getCurrentDamageFactor", 
    "isAvailable", 
    "isLastStage", 
    "isOvercharge", 
    "isUsableShell", 
    "lastShotCharge", 
    "lastShotTimestamp", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.getCurrentDamageFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isLastStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isUsableShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGING", 
    "DISCHARGING", 
    "IDLE", 
    "PAUSE", 
    "STATIC_STATES", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "chargePerSec", 
    "dischargePerSec", 
    "forbiddenShells", 
    "fromMechanicParams", 
    "maxCharge", 
    "maxOvercharge", 
    "stages"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.chargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.dischargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.forbiddenShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.stages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "currentCharge", 
    "currentStage", 
    "currentThreshold", 
    "fromComponentStatus", 
    "getCurrentDamageFactor", 
    "isAvailable", 
    "isLastChargeStage", 
    "isLastStage", 
    "isMaxCharged", 
    "isMaxOverCharged", 
    "isOvercharge", 
    "isTransition", 
    "isUsableShell", 
    "lastShotCharge", 
    "lastShotTimestamp", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.getCurrentDamageFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastChargeStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxCharged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxOverCharged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isUsableShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector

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

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.lerp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastChargeStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxOverCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)