# gui.impl.lobby.crew

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew
- **Objects:** 5
- **Updated:** 2026-12-02 11:11:14

## Objects

### gui.impl.lobby.crew

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "barracks_view", 
    "base_crew_view", 
    "base_tankman_list_view", 
    "container_vews", 
    "crew_cm_handlers", 
    "crew_header_tooltip_view", 
    "crew_helpers", 
    "crew_sounds", 
    "dialogs", 
    "filter", 
    "free_skill_confirmation_dialog", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "member_change_view", 
    "personal_case", 
    "popovers", 
    "states", 
    "tank_change_view", 
    "tankman_container_view", 
    "tooltips", 
    "utils", 
    "widget"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.crew.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.crew.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.tooltips (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.widget (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.container_vews (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.popovers (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.crew_sounds (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.utils (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.tankman_container_view (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.states (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.barracks_view (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.crew_header_tooltip_view (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.member_change_view (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.crew_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.dialogs (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.base_tankman_list_view (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.personal_case (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.filter (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.free_skill_confirmation_dialog (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.crew_cm_handlers (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.tank_change_view (Runtime module namespace reference)
- gui.impl.lobby.crew - **IMPORTS** -> gui.impl.lobby.crew.base_crew_view (Runtime module namespace reference)