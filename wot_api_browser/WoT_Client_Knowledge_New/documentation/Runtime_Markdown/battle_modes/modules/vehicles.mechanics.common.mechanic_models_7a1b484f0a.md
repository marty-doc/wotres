# vehicles.mechanics.common.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.common.mechanic_models
- **Objects:** 8
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.common.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/common/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "IMechanicWithVariants", 
    "MechanicParamsWithVariants", 
    "ReprInjector", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.common.mechanic_models.IMechanicWithVariants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.common.mechanic_models.IMechanicWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_models.IMechanicWithVariants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.common.mechanic_models.ReprInjector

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

### vehicles.mechanics.common.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.common.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.common.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.common.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.common.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.common.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.common.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.common.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.common.mechanic_models.IMechanicWithVariants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_models.IMechanicWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.common.mechanic_models.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)