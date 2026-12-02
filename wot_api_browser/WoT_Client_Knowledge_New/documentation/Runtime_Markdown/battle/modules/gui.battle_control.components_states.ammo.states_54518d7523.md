# gui.battle_control.components_states.ammo.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.components_states.ammo.states
- **Objects:** 22
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.components_states.ammo.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/components_states/ammo/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "CANT_SHOOT_ERROR", 
    "DefaultComponentAmmoState", 
    "IComponentAmmoState", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.AmmoShootPossibility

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

### gui.battle_control.components_states.ammo.states.AmmoShootPossibility._member_type_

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
  "owner_class": "gui.battle_control.components_states.ammo.states.AmmoShootPossibility"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_control.components_states.ammo.states.CANT_SHOOT_ERROR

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState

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

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.IComponentAmmoState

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

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.states.IComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.states.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.components_states.ammo.states.AmmoShootPossibility - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states.AmmoShootPossibility - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.AmmoShootPossibility._member_type_ (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **INHERITS** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.states.IComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.states.CANT_SHOOT_ERROR - **INHERITS** -> __builtin__.object (Runtime class __bases__)