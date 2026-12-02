# vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models
- **Objects:** 53
- **Updated:** 2026-12-02 11:23:24

## Objects

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "BUSTLE_FEED_STATE", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "BustleFeedAmmoMode", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedState", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IMechanicState", 
    "ReprInjector", 
    "ShellMode", 
    "VEHICLE_SETTING", 
    "absolute_import", 
    "division", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode._member_type_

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
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isLocked=False, isDisabled=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode", 
    "isActiveBustleFeed", 
    "isBustleFeedReloadModifierActive", 
    "isBustleShotShell"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isActiveBustleFeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleFeedReloadModifierActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleShotShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.activationTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.fromMechanicParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.modifiedShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.shotReloadFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isSwitchState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.progress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState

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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.VEHICLE_SETTING

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState - **INHERITS** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState.isSwitchState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleShotShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isBustleFeedReloadModifierActive (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **DECLARES_PROPERTY** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.isActiveBustleFeed (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ActiveAmmoMode._member_type_ (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.ShellMode._member_type_ (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS - **DECLARES_METHOD** -> vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)