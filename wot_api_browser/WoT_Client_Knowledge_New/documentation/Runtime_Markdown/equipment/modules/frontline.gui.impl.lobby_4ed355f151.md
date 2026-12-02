# frontline.gui.impl.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby
- **Objects:** 5
- **Updated:** 2026-12-02 10:59:12

## Objects

### frontline.gui.impl.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "hangar_view", 
    "missions", 
    "presenters", 
    "progression_screen_view", 
    "states", 
    "tank_setup", 
    "tooltips", 
    "views"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### frontline.gui.impl.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### frontline.gui.impl.lobby.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.tooltips (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.tank_setup (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.progression_screen_view (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.missions (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.hangar_view (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.views (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.states (Runtime module namespace reference)
- frontline.gui.impl.lobby - **IMPORTS** -> frontline.gui.impl.lobby.presenters (Runtime module namespace reference)