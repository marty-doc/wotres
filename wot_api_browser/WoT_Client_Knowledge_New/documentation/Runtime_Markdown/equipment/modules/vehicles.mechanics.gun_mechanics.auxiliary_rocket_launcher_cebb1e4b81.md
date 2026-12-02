# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher
- **Objects:** 22
- **Updated:** 2026-12-02 11:23:25

## Objects

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AuxiliaryRocketLauncherAmmoMode", 
    "AuxiliaryRocketLauncherAmmoState", 
    "AuxiliaryRocketLauncherCustomIntegrations", 
    "AuxiliaryRocketLauncherState", 
    "AuxiliaryRocketLauncherStatesEvents", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createAuxiliaryRocketLauncherStatesEvents", 
    "custom_integrations", 
    "mechanic_events", 
    "mechanic_models"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActiveMode", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getAmmoMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherCustomIntegrations__sessionProvider", 
    "_AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility", 
    "isPlayerVehicle", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleComponent, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Armor and Protection, Detection and Visibility, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, events)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevState, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isTransition", 
    "isValidForAimingMode", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isValidForAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState"
}

**Additional Topics:** Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents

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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents"
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.createAuxiliaryRocketLauncherStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher - **IMPORTS** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher - **IMPORTS** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher - **IMPORTS** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState - **INHERITS** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_models.AuxiliaryRocketLauncherState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.progress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherState.isValidForAimingMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **INHERITS** -> events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared (Runtime class dictionary)