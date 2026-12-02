# gui.battle_control.components_states.ammo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.components_states.ammo
- **Objects:** 52
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.components_states.ammo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/components_states/ammo/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "AmmoShootPossibility", 
    "AmmoStatesROCollection", 
    "AmmoStatesRWCollection", 
    "DefaultAmmoMode", 
    "DefaultComponentAmmoState", 
    "IAmmoMode", 
    "IComponentAmmoState", 
    "ShellMode", 
    "absolute_import", 
    "collections", 
    "constants", 
    "interfaces", 
    "shells", 
    "states"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.ActiveAmmoMode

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.ActiveAmmoMode._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.ActiveAmmoMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoShootPossibility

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoShootPossibility._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.AmmoShootPossibility"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.components_states.ammo.AmmoStatesROCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ammoStates", 
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "chargeableBurstAmmoState", 
    "extraShotReloadState", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryReloadAmmoState", 
    "temperatureGunAmmoState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.ammoStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultError)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.chargeableBurstAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.extraShotReloadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.stationaryReloadAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesROCollection.temperatureGunAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesROCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ammoStates", 
    "clear", 
    "getReadOnlyCopy", 
    "setAmmoStates"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.ammoStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.getReadOnlyCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.AmmoStatesRWCollection.setAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.AmmoStatesRWCollection"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultAmmoMode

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

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultAmmoMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultAmmoMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultAmmoMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IAmmoMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getActiveMode", 
    "getModifiedShells", 
    "getShellMode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IAmmoMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IAmmoMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.IAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IAmmoMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.IComponentAmmoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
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
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.IComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.IComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.IComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.ShellMode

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

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.ShellMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

## Relationships

- gui.battle_control.components_states.ammo - **IMPORTS** -> gui.battle_control.components_states.ammo.states (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.IAmmoMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.IComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo - **IMPORTS** -> gui.battle_control.components_states.ammo.shells (Runtime module namespace reference)
- gui.battle_control.components_states.ammo - **IMPORTS** -> gui.battle_control.components_states.ammo.interfaces (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.ActiveAmmoMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.ActiveAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.ActiveAmmoMode._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.AmmoShootPossibility - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo - **IMPORTS** -> gui.battle_control.components_states.ammo.collections (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.temperatureGunAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.stationaryReloadAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.extraShotReloadState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.chargeableBurstAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesROCollection.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.ShellMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.ShellMode._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- gui.battle_control.components_states.ammo.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo - **IMPORTS** -> gui.battle_control.components_states.ammo.constants (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection - **INHERITS** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection (Runtime class __bases__)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesRWCollection.getReadOnlyCopy (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesRWCollection.clear (Runtime class dictionary)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.AmmoStatesRWCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.AmmoStatesRWCollection.setAmmoStates (Runtime class dictionary)