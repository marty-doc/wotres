# gui.impl.lobby.account_dashboard

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.account_dashboard
- **Objects:** 5
- **Updated:** 2026-12-02 11:10:21

## Objects

### gui.impl.lobby.account_dashboard

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/account_dashboard/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "account_dashboard_view", 
    "features", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "sound_constants", 
    "states"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.account_dashboard.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.account_dashboard.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.account_dashboard.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.account_dashboard - **IMPORTS** -> gui.impl.lobby.account_dashboard.features (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard - **IMPORTS** -> gui.impl.lobby.account_dashboard.sound_constants (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard - **IMPORTS** -> gui.impl.lobby.account_dashboard.states (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard - **IMPORTS** -> gui.impl.lobby.account_dashboard.account_dashboard_view (Runtime module namespace reference)