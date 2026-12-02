# vehicles.mechanics.gun_mechanics.low_charge_shot.private

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.low_charge_shot.private
- **Objects:** 18
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.low_charge_shot.private

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "LowChargeShotAmmoState", 
    "LowChargeShotMechanicState", 
    "LowChargeShotReloadingState", 
    "LowChargeShotUILogging", 
    "absolute_import", 
    "mechanic_logging", 
    "mechanic_models"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.DEFAULT_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "canShootValidation", 
    "getAmmoMode", 
    "getShootPossibility"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState"
}

**Additional Topics:** Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "calculateTimeLeft", 
    "duration", 
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.calculateTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotReloadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_LowChargeShotUILogging__onShotBlocked", 
    "_LowChargeShotUILogging__sessionProvider", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition", 
    "subscribe"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

**Additional Topics:** Logging and Diagnostics, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicComponent, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.private - **IMPORTS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_logging (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.calculateTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotMechanicState.duration (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private - **IMPORTS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.subscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging._LowChargeShotUILogging__onShotBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.LowChargeShotUILogging.onStatePrepared (Runtime class dictionary)