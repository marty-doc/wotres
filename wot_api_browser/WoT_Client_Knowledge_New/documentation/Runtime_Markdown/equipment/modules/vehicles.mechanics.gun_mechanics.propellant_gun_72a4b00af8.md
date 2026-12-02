# vehicles.mechanics.gun_mechanics.propellant_gun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.propellant_gun
- **Objects:** 58
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.propellant_gun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_PROPELLANT_GUN_MECHANIC_STATE", 
    "DEFAULT_PROPELLANT_GUN_PARAMS", 
    "IPropellantGunComponentParams", 
    "IPropellantGunMechanicState", 
    "PROPELLANT_GUN_STATE", 
    "PropellantGunComponentParams", 
    "PropellantGunMechanicState", 
    "PropellantStatesEvents", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createPropellantStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.DEFAULT_PROPELLANT_GUN_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_PropellantGunMechanicState__isOvercharge", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PropellantGunMechanicState__overchargeStageCount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_PropellantGunMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_PropellantGunMechanicState__isSwitchCooldownActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PropellantGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
    }, 
    {
      "name": "_PropellantGunMechanicState__stageID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_PropellantGunMechanicState__chargeProgress", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__lastShotCharge", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__lastShotTimestamp", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__updateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__isForbiddenShell", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.DEFAULT_PROPELLANT_GUN_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_PropellantGunComponentParams__forbiddenShells", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_PropellantGunComponentParams__stages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PropellantGunComponentParams__chargePerSec", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunComponentParams__maxOvercharge", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunComponentParams__dischargePerSec", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunComponentParams__maxCharge", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.chargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.dischargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.forbiddenShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.stages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState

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

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.getCurrentDamageFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Damage and Destruction, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isLastStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isUsableShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE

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

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.chargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.dischargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.forbiddenShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.stages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState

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

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.getCurrentDamageFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Damage and Destruction, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastChargeStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxCharged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxOverCharged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isUsableShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents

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

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.createPropellantStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastChargeStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxOverCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.propellant_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.propellant_gun - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotCharge (Runtime property descriptor)