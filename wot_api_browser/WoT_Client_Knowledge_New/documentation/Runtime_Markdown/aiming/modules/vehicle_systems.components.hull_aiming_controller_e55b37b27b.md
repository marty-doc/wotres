# vehicle_systems.components.hull_aiming_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/vehicle_systems.components.hull_aiming_controller
- **Objects:** 14
- **Updated:** 2026-12-02 11:23:20

## Objects

### vehicle_systems.components.hull_aiming_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/hull_aiming_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "HullAimingController", 
    "HullAimingSystem", 
    "VEHICLE_SIEGE_STATE", 
    "absolute_import", 
    "registerComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingController.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.hull_aiming_controller.HullAimingController.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingController.setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleFilter, vehicleDescriptor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AimingDeactivated", 
    "Reactions", 
    "_HullAimingSystem__deactivateAiming", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingSystem._HullAimingSystem__deactivateAiming

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimingComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.HullAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingSystem"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE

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

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Entities and Components, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.hull_aiming_controller.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- vehicle_systems.components.hull_aiming_controller.HullAimingController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.hull_aiming_controller.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.HullAimingController.destroy (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.HullAimingController.setData (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.hull_aiming_controller.HullAimingSystem - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.HullAimingSystem.update (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingSystem - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.HullAimingSystem._HullAimingSystem__deactivateAiming (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE - **DECLARES_METHOD** -> vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller - **IMPORTS** -> CGF (Runtime module namespace reference)