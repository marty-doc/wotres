# vehicles.mechanics.mechanic_inputs.mechanic_single_input

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_inputs.mechanic_single_input
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_inputs.mechanic_single_input

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_single_input.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseMechanicInput", 
    "MechanicInputProfile", 
    "MechanicSingleInput", 
    "absolute_import"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_register", 
    "onComponentAvatarReady", 
    "onComponentDestroyed"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput"
}

**Additional Topics:** Entities and Components, User Interface, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Controls and Input

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "activate", 
    "attach", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile"
}

**Additional Topics:** Damage and Destruction, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicSingleInput

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

## Relationships

- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.attach (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.activate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.deactivate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicSingleInput - **INHERITS** -> vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput._register (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentDestroyed (Runtime class dictionary)