# vehicles.mechanics.gun_mechanics.temperature.overheat_gun

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.temperature.overheat_gun
- **Objects:** 28
- **Updated:** 2026-12-02 11:23:28

## Objects

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "DEFAULT_OVERHEAT_COMPONENT_PARAMS", 
    "DEFAULT_OVERHEAT_MECHANIC_STATE", 
    "IOverheatGunComponentParams", 
    "IOverheatGunMechanicState", 
    "OVERHEAT_GUN_STATE", 
    "OverheatGunAmmoState", 
    "OverheatGunComponentParams", 
    "OverheatGunMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.DEFAULT_OVERHEAT_COMPONENT_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OverheatGunComponentParams__overheatOffPercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatOffThreshold", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatWarnPercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.DEFAULT_OVERHEAT_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_OverheatGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
    }, 
    {
      "name": "_OverheatGunMechanicState__overheatState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatWarnPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overheatState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.isOverheated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, temperatureGunState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OVERHEAT_GUN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OverheatGunAmmoState__sessionProvider", 
    "canShootValidation", 
    "getSpecialReloadMessage"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffThreshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatWarnPercent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "isTransition", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overheatState, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isOverheated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, temperatureGunState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OVERHEAT_GUN_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun - **IMPORTS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.getSpecialReloadMessage (Runtime class dictionary)