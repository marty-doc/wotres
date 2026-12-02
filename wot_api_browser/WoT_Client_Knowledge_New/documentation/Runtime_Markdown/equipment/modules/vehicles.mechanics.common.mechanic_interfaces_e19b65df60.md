# vehicles.mechanics.common.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.common.mechanic_interfaces
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.common.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/common/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IMechanicComponent", 
    "IMechanicComponentLogic", 
    "IMechanicWithVariants", 
    "IVehicleSlotComponent", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic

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

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehicleSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent.getVehicleSlotName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent - **DECLARES_METHOD** -> vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent.getVehicleSlotName (Runtime class dictionary)