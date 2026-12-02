# story_mode.gui.battle_control.battle_constant

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/story_mode.gui.battle_control.battle_constant
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:52

## Objects

### story_mode.gui.battle_control.battle_constant

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/battle_control/battle_constant.pyc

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.battle_constant.ConstInjector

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.battle_constant.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.battle_constant.ConstInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.battle_constant.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.battle_constant.ConstInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### story_mode.gui.battle_control.battle_constant.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.battle_control.battle_constant.ConstInjector"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### story_mode.gui.battle_control.battle_constant.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SCC_DISABLE_SHOT", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.VEHICLE_VIEW_STATE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

## Relationships

- story_mode.gui.battle_control.battle_constant - **IMPORTS** -> gui.battle_control.battle_constants (Runtime module namespace reference)
- story_mode.gui.battle_control.battle_constant.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.battle_constant.ConstInjector - **DECLARES_METHOD** -> story_mode.gui.battle_control.battle_constant.ConstInjector._isEligible (Runtime class dictionary)
- story_mode.gui.battle_control.battle_constant.ConstInjector - **DECLARES_METHOD** -> story_mode.gui.battle_control.battle_constant.ConstInjector.inject (Runtime class dictionary)
- story_mode.gui.battle_control.battle_constant.ConstInjector - **DECLARES_METHOD** -> story_mode.gui.battle_control.battle_constant.ConstInjector.getExtraAttrs (Runtime class dictionary)
- story_mode.gui.battle_control.battle_constant.VEHICLE_VIEW_STATE - **INHERITS** -> gui.battle_control.battle_constants.VEHICLE_VIEW_STATE (Runtime class __bases__)
- story_mode.gui.battle_control.battle_constant.VEHICLE_VIEW_STATE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)