# vehicles.mechanics.gun_mechanics.shell_params_switcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.shell_params_switcher
- **Objects:** 42
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.shell_params_switcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS", 
    "DEFAULT_SHELL_PARAMS_SWITCHER_STATE", 
    "IShellParamsSwitcherComponentParams", 
    "IShellParamsSwitcherMechanicState", 
    "SERVER_TICK_LENGTH", 
    "SHELL_PARAMS_SWITCHER_STATE", 
    "ShellParamsSwitcherAmmoMode", 
    "ShellParamsSwitcherAmmoState", 
    "ShellParamsSwitcherComponentParams", 
    "ShellParamsSwitcherMechanicState", 
    "ShellParamsSwitcherStatesEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createShellParamsSwitcherStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.DEFAULT_SHELL_PARAMS_SWITCHER_PARAMS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherComponentParams__shellSubtypes", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.DEFAULT_SHELL_PARAMS_SWITCHER_STATE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_ShellParamsSwitcherMechanicState__mask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__endTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__shellCD", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__lastActiveShotTimestamp", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_ShellParamsSwitcherMechanicState__baseState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromMechanicParams", 
    "shellSubtypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.shellSubtypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "baseState", 
    "isActive", 
    "isCritState", 
    "isNoAmmo", 
    "lastActiveShotTimestamp", 
    "mechanicSubtype", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.baseState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isCritState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isNoAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.mechanicSubtype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Timers and Scheduling, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE_STATES_ALL", 
    "CHARGED", 
    "NOT_CHARGED", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "SWITCHING_STATES", 
    "_IDX_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "fromMechanicParams", 
    "shellSubtypes"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.shellSubtypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "baseState", 
    "fromComponentStatus", 
    "isActive", 
    "isCritState", 
    "isNoAmmo", 
    "isTransition", 
    "lastActiveShotTimestamp", 
    "mechanicSubtype", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.baseState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, publicStatus, params, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isCritState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isNoAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.mechanicSubtype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents._createCoreIntegration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.activateEventsContainer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (withDebug=True, withCGF=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.createShellParamsSwitcherStatesEvents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher - **IMPORTS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher - **IMPORTS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.ShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher - **IMPORTS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.IShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher - **EXPOSES_RUNTIME_INSTANCE** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams (Instance found in module global namespace)