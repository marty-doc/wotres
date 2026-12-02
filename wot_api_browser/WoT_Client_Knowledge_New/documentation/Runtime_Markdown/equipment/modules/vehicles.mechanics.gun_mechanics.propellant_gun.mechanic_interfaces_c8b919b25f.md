# vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces
- **Objects:** 25
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IMechanicState", 
    "IPropellantGunComponentParams", 
    "IPropellantGunMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IMechanicState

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

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams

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

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.chargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.dischargePerSec

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.forbiddenShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.maxCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.maxOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.stages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState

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

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.currentCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.currentThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.getCurrentDamageFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Damage and Destruction, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isLastStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isOvercharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isUsableShell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Ballistics and Shells, Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.lastShotCharge

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.lastShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)