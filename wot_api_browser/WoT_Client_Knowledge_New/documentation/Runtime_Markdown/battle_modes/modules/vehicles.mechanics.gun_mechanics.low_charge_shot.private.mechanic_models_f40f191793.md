# vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models
- **Objects:** 36
- **Updated:** 2026-12-02 11:23:26

## Objects

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/private/mechanic_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "BigWorld", 
    "CANT_SHOOT_ERROR", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IMechanicState", 
    "LowChargeShotAmmoMode", 
    "LowChargeShotAmmoState", 
    "LowChargeShotMechanicState", 
    "LowChargeShotReloadingState", 
    "ReprInjector", 
    "ShellMode", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility._member_type_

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
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.CANT_SHOOT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getShellMode"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.calculateTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.fromComponentStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.isTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotReloadingState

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

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode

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

### vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

## Relationships

- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotReloadingState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models - **IMPORTS** -> typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState - **INHERITS** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState - **INHERITS** -> vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.calculateTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState - **DECLARES_PROPERTY** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.LowChargeShotMechanicState.duration (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.ShellMode._member_type_ (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode - **DECLARES_METHOD** -> vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.private.mechanic_models - **IMPORTS** -> BigWorld (Runtime module namespace reference)