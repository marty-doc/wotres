# vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models
- **Objects:** 57
- **Updated:** 2026-12-02 11:23:27

## Objects

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/shell_params_switcher/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "BigWorld", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IShellParamsSwitcherComponentParams", 
    "IShellParamsSwitcherMechanicState", 
    "ReprInjector", 
    "SHELL_PARAMS_SWITCHER_MASK", 
    "SHELL_PARAMS_SWITCHER_STATE", 
    "ShellMode", 
    "ShellParamsSwitcherAmmoMode", 
    "ShellParamsSwitcherAmmoState", 
    "ShellParamsSwitcherComponentParams", 
    "ShellParamsSwitcherMechanicState", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_SHELLS", 
    "MODIFIED_SHELLS", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.shellSubtypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.baseState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isCritState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isNoAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.mechanicSubtype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_MASK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MODULE_CRIT", 
    "NONE", 
    "NO_AMMO"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode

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

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.shellSubtypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.baseState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, publicStatus, params, shellCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isCritState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isNoAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.mechanicSubtype

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.timeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ActiveAmmoMode._member_type_ (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isActive (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isCritState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.timeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.isNoAmmo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.lastActiveShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.baseState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherMechanicState.mechanicSubtype (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.SHELL_PARAMS_SWITCHER_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams - **INHERITS** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_interfaces.IShellParamsSwitcherComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.IShellParamsSwitcherComponentParams.shellSubtypes (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.ShellMode._member_type_ (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.shell_params_switcher.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)