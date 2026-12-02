# gui.battle_control.components_states.ammo.collections

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_control.components_states.ammo.collections
- **Objects:** 29
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.components_states.ammo.collections

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/components_states/ammo/collections.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "AmmoStatesROCollection", 
    "AmmoStatesRWCollection", 
    "DefaultAmmoMode", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "findFirst", 
    "typing", 
    "viewvalues"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoShootPossibility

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoShootPossibility._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoShootPossibility"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.ammoStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultError)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.chargeableBurstAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.extraShotReloadState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.stationaryReloadAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.temperatureGunAmmoState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.ammoStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.getReadOnlyCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.setAmmoStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ammoStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.DefaultAmmoMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.DefaultAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.collections.DefaultAmmoMode"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.collections.VehicleMechanicKeys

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.collections.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.collections.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.battle_control.components_states.ammo.collections.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.AmmoShootPossibility - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.temperatureGunAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.stationaryReloadAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.extraShotReloadState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.chargeableBurstAmmoState (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection - **INHERITS** -> gui.battle_control.components_states.ammo.collections.AmmoStatesROCollection (Runtime class __bases__)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.getReadOnlyCopy (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.clear (Runtime class dictionary)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection - **DECLARES_PROPERTY** -> gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.ammoStates (Runtime property descriptor)
- gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.collections.AmmoStatesRWCollection.setAmmoStates (Runtime class dictionary)