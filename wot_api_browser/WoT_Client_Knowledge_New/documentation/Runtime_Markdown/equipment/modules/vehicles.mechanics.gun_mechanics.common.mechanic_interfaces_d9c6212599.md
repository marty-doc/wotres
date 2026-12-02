# vehicles.mechanics.gun_mechanics.common.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.common.mechanic_interfaces
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/common/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGunMechanicComponent", 
    "IMechanicComponentLogic", 
    "IVehicleGunSlotComponent", 
    "absolute_import"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)