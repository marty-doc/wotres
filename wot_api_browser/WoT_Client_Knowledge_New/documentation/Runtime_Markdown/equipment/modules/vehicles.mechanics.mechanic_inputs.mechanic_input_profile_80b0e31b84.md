# vehicles.mechanics.mechanic_inputs.mechanic_input_profile

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_inputs.mechanic_input_profile
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_input_profile.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Input", 
    "MechanicInputProfile", 
    "PlayerVehicleInputPredicate", 
    "TriggerEvent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "makeCallbackWeak", 
    "weakref"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile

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

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile"
}

**Additional Topics:** Damage and Destruction, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Events and Handlers, Controls and Input, Platform and System Integration, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent"
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Controls and Input, Logging and Diagnostics, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Controls and Input, Vehicles

## Relationships

- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent - **DECLARES_PROPERTY** -> vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent.name (Runtime property descriptor)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.attach (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.activate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.deactivate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile - **IMPORTS** -> weakref (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile - **IMPORTS** -> Input (Runtime module namespace reference)