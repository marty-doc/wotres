# gui.battle_control.components_states.ammo.shells

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.battle_control.components_states.ammo.shells
- **Objects:** 13
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.components_states.ammo.shells

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/components_states/ammo/shells.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ActiveAmmoMode", 
    "DefaultAmmoMode", 
    "IAmmoMode", 
    "ShellMode", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.shells.ActiveAmmoMode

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

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.ActiveAmmoMode._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.shells.ActiveAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode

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

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.DefaultAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.IAmmoMode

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

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.IAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.IAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.IAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.IAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.IAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.IAmmoMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.ShellMode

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

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.shells.ShellMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.shells.ShellMode"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Entities and Components

## Relationships

- gui.battle_control.components_states.ammo.shells.IAmmoMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.IAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.IAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.IAmmoMode.getModifiedShells (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.ShellMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.ShellMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.ShellMode._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.shells.ActiveAmmoMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.ActiveAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.ActiveAmmoMode._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode (Runtime class __bases__)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.shells.DefaultAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.shells.DefaultAmmoMode.getModifiedShells (Runtime class dictionary)