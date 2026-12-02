# gui.impl.lobby.mode_selector

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector
- **Objects:** 5
- **Updated:** 2026-12-02 11:12:38

## Objects

### gui.impl.lobby.mode_selector

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "battle_session_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "items", 
    "mode_selector_data_provider", 
    "mode_selector_view", 
    "sound_constants", 
    "states", 
    "tooltips"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.tooltips (Runtime module namespace reference)
- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.mode_selector_data_provider (Runtime module namespace reference)
- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.mode_selector_view (Runtime module namespace reference)
- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.items (Runtime module namespace reference)
- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.sound_constants (Runtime module namespace reference)
- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.states (Runtime module namespace reference)
- gui.impl.lobby.mode_selector - **IMPORTS** -> gui.impl.lobby.mode_selector.battle_session_view (Runtime module namespace reference)