# vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "MechanicParamsWithVariants", 
    "ReprInjector", 
    "SpecBoostModeMechanicParams", 
    "SpecBoostModeMechanicState", 
    "SpecBoostModeMechanicVariant", 
    "absolute_import", 
    "division", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "progress", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams", 
    "vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMBAT_THROTTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicVariant", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant - **INHERITS** -> items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant._member_type_ (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)