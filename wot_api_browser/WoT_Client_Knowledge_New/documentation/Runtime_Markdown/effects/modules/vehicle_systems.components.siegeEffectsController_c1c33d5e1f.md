# vehicle_systems.components.siegeEffectsController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/vehicle_systems.components.siegeEffectsController
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.siegeEffectsController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/siegeEffectsController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "SiegeEffectsController", 
    "VEHICLE_SIEGE_STATE", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController._SiegeEffectsController__shake

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.siegeEffectsController.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController - **DECLARES_METHOD** -> vehicle_systems.components.siegeEffectsController.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.components.siegeEffectsController - **IMPORTS** -> CGF (Runtime module namespace reference)