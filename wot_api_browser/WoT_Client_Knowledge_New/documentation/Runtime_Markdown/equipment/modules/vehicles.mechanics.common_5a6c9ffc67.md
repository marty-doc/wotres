# vehicles.mechanics.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.common
- **Objects:** 9
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/common/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IMechanicComponent", 
    "IMechanicComponentLogic", 
    "IMechanicWithVariants", 
    "MechanicParamsWithVariants", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.common.IMechanicComponent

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

### vehicles.mechanics.common.IMechanicComponentLogic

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

### vehicles.mechanics.common.IMechanicComponentLogic.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.common.IMechanicComponentLogic.vehicleMechanicKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.IMechanicComponentLogic"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.common.IMechanicWithVariants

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

### vehicles.mechanics.common.IMechanicWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.IMechanicWithVariants"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.common.MechanicParamsWithVariants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.common.MechanicParamsWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.MechanicParamsWithVariants"
}

**Additional Topics:** Vehicles

## Relationships

- vehicles.mechanics.common.MechanicParamsWithVariants - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.common.MechanicParamsWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.common.MechanicParamsWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.IMechanicWithVariants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.IMechanicWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.common.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common - **IMPORTS** -> vehicles.mechanics.common.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.common - **IMPORTS** -> vehicles.mechanics.common.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.common.IMechanicComponentLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.common.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.common.IMechanicComponentLogic - **DECLARES_PROPERTY** -> vehicles.mechanics.common.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.common.IMechanicComponent - **INHERITS** -> vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.mechanics.common.IMechanicComponent - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)