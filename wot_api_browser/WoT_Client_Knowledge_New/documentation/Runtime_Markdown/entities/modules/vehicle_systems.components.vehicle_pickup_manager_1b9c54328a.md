# vehicle_systems.components.vehicle_pickup_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.vehicle_pickup_manager
- **Objects:** 5
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.components.vehicle_pickup_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/vehicle_pickup_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "VehiclePickupComponent", 
    "VehiclePickupSystem", 
    "absolute_import", 
    "math"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_ANGLE_DEVIATION", 
    "MAX_LIFETIME", 
    "appearance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent.appearance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PickupActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Vehicles

## Relationships

- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent.appearance (Runtime property descriptor)
- vehicle_systems.components.vehicle_pickup_manager - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_pickup_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_pickup_manager - **IMPORTS** -> math (Runtime module namespace reference)