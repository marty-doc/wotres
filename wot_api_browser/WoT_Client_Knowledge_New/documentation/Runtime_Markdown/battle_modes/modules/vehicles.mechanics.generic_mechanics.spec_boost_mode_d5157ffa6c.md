# vehicles.mechanics.generic_mechanics.spec_boost_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.spec_boost_mode
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.generic_mechanics.spec_boost_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "DEFAULT_SPEC_BOOST_MODE_PARAMS", 
    "DEFAULT_SPEC_BOOST_MODE_STATE", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "SpecBoostModeMechanicParams", 
    "SpecBoostModeMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.DEFAULT_SPEC_BOOST_MODE_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_mechanicVariant", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.DEFAULT_SPEC_BOOST_MODE_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SpecBoostModeMechanicState__baseTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SpecBoostModeMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SpecBoostModeMechanicState__endTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.spec_boost_mode - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState (Instance found in module global namespace)
- vehicles.mechanics.generic_mechanics.spec_boost_mode - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams (Instance found in module global namespace)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode - **IMPORTS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.spec_boost_mode - **IMPORTS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams - **INHERITS** -> vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.state (Runtime property descriptor)