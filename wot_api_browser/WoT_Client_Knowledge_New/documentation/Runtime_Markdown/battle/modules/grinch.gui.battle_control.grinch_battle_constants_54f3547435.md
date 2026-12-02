# grinch.gui.battle_control.grinch_battle_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.battle_control.grinch_battle_constants
- **Objects:** 6
- **Updated:** 2026-12-02 11:00:23

## Objects

### grinch.gui.battle_control.grinch_battle_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_control/grinch_battle_constants.pyc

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

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector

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

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.grinch_battle_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.grinch_battle_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.battle_control.grinch_battle_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_control.grinch_battle_constants.ConstInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_control.grinch_battle_constants.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BEING_CHASED_BY_MISSILE", 
    "DART_STUN", 
    "HEALING_INTERRUPTED", 
    "SONAR", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Vehicles

## Relationships

- grinch.gui.battle_control.grinch_battle_constants - **IMPORTS** -> gui.battle_control.battle_constants (Runtime module namespace reference)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector - **DECLARES_METHOD** -> grinch.gui.battle_control.grinch_battle_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector - **DECLARES_METHOD** -> grinch.gui.battle_control.grinch_battle_constants.ConstInjector.inject (Runtime class dictionary)
- grinch.gui.battle_control.grinch_battle_constants.ConstInjector - **DECLARES_METHOD** -> grinch.gui.battle_control.grinch_battle_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch.gui.battle_control.grinch_battle_constants.VEHICLE_VIEW_STATE - **INHERITS** -> gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- grinch.gui.battle_control.grinch_battle_constants.VEHICLE_VIEW_STATE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)