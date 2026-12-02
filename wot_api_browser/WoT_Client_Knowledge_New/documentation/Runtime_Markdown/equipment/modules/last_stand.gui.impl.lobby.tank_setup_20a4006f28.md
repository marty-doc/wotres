# last_stand.gui.impl.lobby.tank_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby.tank_setup
- **Objects:** 3
- **Updated:** 2026-12-02 11:21:00

## Objects

### last_stand.gui.impl.lobby.tank_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "LSFittingTypes", 
    "LSTankSetupConstants", 
    "absolute_import", 
    "array_provider", 
    "backports", 
    "dialogs", 
    "interactor"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.LSFittingTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_EQUIPMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.impl.lobby.tank_setup.LSTankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui.impl.lobby.tank_setup - **IMPORTS** -> last_stand.gui.impl.lobby.tank_setup.interactor (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup - **IMPORTS** -> last_stand.gui.impl.lobby.tank_setup.dialogs (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.LSFittingTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup - **IMPORTS** -> last_stand.gui.impl.lobby.tank_setup.array_provider (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup.LSTankSetupConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup - **IMPORTS** -> last_stand.gui.impl.lobby.tank_setup.backports (Runtime module namespace reference)