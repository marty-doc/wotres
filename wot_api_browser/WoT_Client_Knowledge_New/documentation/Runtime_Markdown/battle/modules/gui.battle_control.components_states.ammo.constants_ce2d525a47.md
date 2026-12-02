# gui.battle_control.components_states.ammo.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.components_states.ammo.constants
- **Objects:** 13
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.components_states.ammo.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/components_states/ammo/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "AmmoShootPossibility", 
    "Enum", 
    "IntEnum", 
    "ShellMode", 
    "VehicleMechanicKeys", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.constants.ActiveAmmoMode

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

### gui.battle_control.components_states.ammo.constants.ActiveAmmoMode._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.constants.ActiveAmmoMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.constants.AmmoShootPossibility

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

### gui.battle_control.components_states.ammo.constants.AmmoShootPossibility._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.constants.AmmoShootPossibility"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.components_states.ammo.constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.constants.Enum"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.constants.Enum"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.constants.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.constants.IntEnum._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.constants.IntEnum"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.components_states.ammo.constants.ShellMode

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

### gui.battle_control.components_states.ammo.constants.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.constants.ShellMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.constants.VehicleMechanicKeys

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

## Relationships

- gui.battle_control.components_states.ammo.constants.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.Enum - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.constants.Enum._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.constants.Enum - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.constants.Enum._convert (Runtime class dictionary)
- gui.battle_control.components_states.ammo.constants.ActiveAmmoMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.ActiveAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.constants.ActiveAmmoMode._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.constants.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.AmmoShootPossibility - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.constants.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.constants.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.IntEnum - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.constants.IntEnum._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.constants.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.constants.ShellMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.constants.ShellMode._member_type_ (Runtime class dictionary)