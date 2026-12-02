# vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces
- **Objects:** 12
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "IMechanicState", 
    "IMechanicWithVariants", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants.mechanicVariant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces - **IMPORTS** -> typing (Runtime module namespace reference)