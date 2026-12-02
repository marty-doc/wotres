# vehicles.mechanics.gun_mechanics.low_charge_shot.public

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.low_charge_shot.public
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.low_charge_shot.public

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "LowChargeShotPublicMechanicState", 
    "LowChargeShotPublicStatesEvents", 
    "LowChargeShotReloadingState", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createLowChargeShotPublicStatesEvents", 
    "mechanic_events", 
    "mechanic_models"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.DEFAULT_MECHANIC_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotReloadingState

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.createLowChargeShotPublicStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.public - **IMPORTS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public - **IMPORTS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Instance found in module global namespace)