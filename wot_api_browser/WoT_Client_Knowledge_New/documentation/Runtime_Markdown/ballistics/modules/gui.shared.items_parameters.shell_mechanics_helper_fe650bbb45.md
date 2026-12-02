# gui.shared.items_parameters.shell_mechanics_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.shared.items_parameters.shell_mechanics_helper
- **Objects:** 22
- **Updated:** 2026-12-02 11:17:05

## Objects

### gui.shared.items_parameters.shell_mechanics_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/shell_mechanics_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "Enum", 
    "List", 
    "Optional", 
    "ShellMechanicState", 
    "TYPE_CHECKING", 
    "Tuple", 
    "VehicleMechanicKeys", 
    "_MECHANICS_PARAMS_HANDLERS", 
    "_getBustleFeedParams", 
    "_getDefaultShellMechanic", 
    "_getDefaultShellParams", 
    "_getLowChargeParams", 
    "_getShellCalibrationParams", 
    "_getSwitchedParams", 
    "absolute_import", 
    "getShellParameters", 
    "getVehicleDescriptorWithoutMechanic", 
    "hasVehicleDescrMechanic", 
    "params_helper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_mechanics_helper.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_mechanics_helper.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_mechanics_helper.List"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "UNDEFINED", 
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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState._member_type_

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
  "owner_class": "gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.items_parameters.shell_mechanics_helper.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_mechanics_helper.Tuple"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.items_parameters.shell_mechanics_helper._getBustleFeedParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper._getDefaultShellMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper._getDefaultShellParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper._getLowChargeParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper._getShellCalibrationParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper._getSwitchedParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shell, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.getShellParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, shell)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_mechanics_helper.getVehicleDescriptorWithoutMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vDescr, mechanicToDrop)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Python API and Object Model

### gui.shared.items_parameters.shell_mechanics_helper.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface

## Relationships

- gui.shared.items_parameters.shell_mechanics_helper.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.Tuple - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_mechanics_helper.Tuple._gorg (Runtime class dictionary)
- gui.shared.items_parameters.shell_mechanics_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.Enum - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_mechanics_helper.Enum._member_type_ (Runtime class dictionary)
- gui.shared.items_parameters.shell_mechanics_helper.Enum - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_mechanics_helper.Enum._convert (Runtime class dictionary)
- gui.shared.items_parameters.shell_mechanics_helper.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.List - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_mechanics_helper.List._gorg (Runtime class dictionary)
- gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_mechanics_helper.ShellMechanicState._member_type_ (Runtime class dictionary)
- gui.shared.items_parameters.shell_mechanics_helper - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)