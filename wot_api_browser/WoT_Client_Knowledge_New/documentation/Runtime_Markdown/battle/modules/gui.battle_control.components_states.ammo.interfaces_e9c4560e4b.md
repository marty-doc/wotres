# gui.battle_control.components_states.ammo.interfaces

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.components_states.ammo.interfaces
- **Objects:** 14
- **Updated:** 2026-12-02 11:03:57

## Objects

### gui.battle_control.components_states.ammo.interfaces

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/components_states/ammo/interfaces.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IAmmoMode", 
    "IComponentAmmoState", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode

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

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getActiveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getModifiedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getShellMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IAmmoMode"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Entities and Components

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState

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

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canChangeVehicleSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canShootValidation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Security and Validation

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getAmmoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShellReloadTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currShell, shellChangeTime, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Ballistics and Shells, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShootPossibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShotsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getSpecialReloadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.isReloadingBlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canShootValidation (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getAmmoMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShootPossibility (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.getShotsAmount (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getActiveMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getShellMode (Runtime class dictionary)
- gui.battle_control.components_states.ammo.interfaces.IAmmoMode - **DECLARES_METHOD** -> gui.battle_control.components_states.ammo.interfaces.IAmmoMode.getModifiedShells (Runtime class dictionary)