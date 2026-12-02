# story_mode.gui.impl.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.gui.impl.lobby
- **Objects:** 5
- **Updated:** 2026-12-02 11:22:57

## Objects

### story_mode.gui.impl.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "absolute_import", 
    "base_prb_view", 
    "battle_result_stat_tooltip", 
    "battle_result_view", 
    "difficulty_hint_checker", 
    "difficulty_tooltip", 
    "event_banner_tooltip", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "mission_selection_view", 
    "mission_tooltip", 
    "mode_selector", 
    "newbie_banner_tooltip", 
    "states", 
    "story_mode_event_banner", 
    "web_view"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### story_mode.gui.impl.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### story_mode.gui.impl.lobby.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode.gui.impl.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.difficulty_hint_checker (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.web_view (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.story_mode_event_banner (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.battle_result_view (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.battle_result_stat_tooltip (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.mission_tooltip (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.mission_selection_view (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.states (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.difficulty_tooltip (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.mode_selector (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.newbie_banner_tooltip (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.event_banner_tooltip (Runtime module namespace reference)
- story_mode.gui.impl.lobby - **IMPORTS** -> story_mode.gui.impl.lobby.base_prb_view (Runtime module namespace reference)