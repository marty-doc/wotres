# battle_royale.gui.battle_control.battle_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.battle_control.battle_constants
- **Objects:** 5
- **Updated:** 2026-12-02 10:57:34

## Objects

### battle_royale.gui.battle_control.battle_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_control/battle_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BrTimerViewState", 
    "TIMER_VIEW_STATE", 
    "ZONE_STATE", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_control.battle_constants.BrTimerViewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DAMAGING", 
    "fromZone"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.TIMER_VIEW_STATE"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Timers and Scheduling

### battle_royale.gui.battle_control.battle_constants.BrTimerViewState.fromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_control.battle_constants.BrTimerViewState"
}

**Additional Topics:** User Interface, Equipment and Consumables, Maps and Environment, Timers and Scheduling

### battle_royale.gui.battle_control.battle_constants.TIMER_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Timers and Scheduling

### battle_royale.gui.battle_control.battle_constants.ZONE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

## Relationships

- battle_royale.gui.battle_control.battle_constants.TIMER_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.battle_constants.ZONE_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.battle_constants.BrTimerViewState - **INHERITS** -> gui.battle_control.battle_constants.TIMER_VIEW_STATE (Runtime class __bases__)
- battle_royale.gui.battle_control.battle_constants.BrTimerViewState - **DECLARES_METHOD** -> battle_royale.gui.battle_control.battle_constants.BrTimerViewState.fromZone (Runtime class dictionary)