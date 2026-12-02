# gui.impl.lobby.hangar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar
- **Objects:** 5
- **Updated:** 2026-12-02 11:12:04

## Objects

### gui.impl.lobby.hangar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "absolute_import", 
    "base", 
    "buy_vehicle_view", 
    "dialogs", 
    "easy_tank_equip_state", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "playlists_states", 
    "presenters", 
    "random", 
    "states", 
    "states_registration", 
    "sub_views"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.buy_vehicle_view (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.dialogs (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.random (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.easy_tank_equip_state (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.states (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.base (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.sub_views (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.presenters (Runtime module namespace reference)
- gui.impl.lobby.hangar - **IMPORTS** -> gui.impl.lobby.hangar.states_registration (Runtime module namespace reference)