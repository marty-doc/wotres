# last_stand.gui.battle_control.ls_battle_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.ls_battle_constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:20:29

## Objects

### last_stand.gui.battle_control.ls_battle_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/ls_battle_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ConstInjector", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "battle_constants"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.ls_battle_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.ls_battle_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.ls_battle_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.ls_battle_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.ls_battle_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.battle_control.ls_battle_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.ls_battle_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_control.ls_battle_constants.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- last_stand.gui.battle_control.ls_battle_constants - **IMPORTS** -> gui.battle_control.battle_constants (Runtime module namespace reference)
- last_stand.gui.battle_control.ls_battle_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.ls_battle_constants.ConstInjector - **DECLARES_METHOD** -> last_stand.gui.battle_control.ls_battle_constants.ConstInjector._isEligible (Runtime class dictionary)
- last_stand.gui.battle_control.ls_battle_constants.ConstInjector - **DECLARES_METHOD** -> last_stand.gui.battle_control.ls_battle_constants.ConstInjector.inject (Runtime class dictionary)
- last_stand.gui.battle_control.ls_battle_constants.ConstInjector - **DECLARES_METHOD** -> last_stand.gui.battle_control.ls_battle_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- last_stand.gui.battle_control.ls_battle_constants.VEHICLE_VIEW_STATE - **INHERITS** -> gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- last_stand.gui.battle_control.ls_battle_constants.VEHICLE_VIEW_STATE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)