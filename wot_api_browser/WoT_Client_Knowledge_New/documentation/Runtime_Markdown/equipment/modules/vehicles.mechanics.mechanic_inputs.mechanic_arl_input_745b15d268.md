# vehicles.mechanics.mechanic_inputs.mechanic_arl_input

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.mechanic_inputs.mechanic_arl_input
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:29

## Objects

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_arl_input.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "AuxiliaryRocketLauncherInput", 
    "AuxiliaryRocketLauncherInputPredicate", 
    "BaseMechanicInput", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "IMechanicStatesListenerLogic", 
    "MechanicInputProfile", 
    "PlayerVehicleInputPredicate", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "avatar_getter", 
    "eventHandler"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInputPredicate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate"
  ]
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput"
}

**Additional Topics:** Entities and Components, User Interface, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Controls and Input

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateObservation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic"
}

**Additional Topics:** Detection and Visibility, Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Controls and Input, Timers and Scheduling, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic"
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.attach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile"
}

**Additional Topics:** Damage and Destruction, Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.PlayerVehicleInputPredicate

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Controls and Input, Vehicles

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.eventHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input, Vehicles

## Relationships

- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInputPredicate - **INHERITS** -> vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.attach (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.activate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.deactivate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.PlayerVehicleInputPredicate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput - **INHERITS** -> vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput - **INHERITS** -> events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput._register (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic - **DECLARES_METHOD** -> vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)