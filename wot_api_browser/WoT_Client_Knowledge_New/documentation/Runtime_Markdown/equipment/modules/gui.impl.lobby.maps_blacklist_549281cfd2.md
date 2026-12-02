# gui.impl.lobby.maps_blacklist

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.maps_blacklist
- **Objects:** 5
- **Updated:** 2026-12-02 11:12:31

## Objects

### gui.impl.lobby.maps_blacklist

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/maps_blacklist/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "maps_blacklist_confirm_view", 
    "maps_blacklist_view", 
    "states"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.maps_blacklist.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.impl.lobby.maps_blacklist.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.maps_blacklist.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.maps_blacklist.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.maps_blacklist - **IMPORTS** -> gui.impl.lobby.maps_blacklist.maps_blacklist_view (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist - **IMPORTS** -> gui.impl.lobby.maps_blacklist.states (Runtime module namespace reference)
- gui.impl.lobby.maps_blacklist - **IMPORTS** -> gui.impl.lobby.maps_blacklist.maps_blacklist_confirm_view (Runtime module namespace reference)