# gui.impl.lobby.battle_results

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.impl.lobby.battle_results
- **Objects:** 5
- **Updated:** 2026-12-02 11:10:48

## Objects

### gui.impl.lobby.battle_results

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/battle_results/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "flag_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "missions_progress", 
    "random_battle_results_view", 
    "random_packers", 
    "sounds", 
    "states", 
    "submodel_presenters", 
    "tooltips_packers"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.battle_results.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.battle_results.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.battle_results.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.flag_view (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.tooltips_packers (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.sounds (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.random_battle_results_view (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.missions_progress (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.states (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.submodel_presenters (Runtime module namespace reference)
- gui.impl.lobby.battle_results - **IMPORTS** -> gui.impl.lobby.battle_results.random_packers (Runtime module namespace reference)