# last_stand.gui.impl.lobby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.impl.lobby
- **Objects:** 5
- **Updated:** 2026-12-02 11:20:49

## Objects

### last_stand.gui.impl.lobby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/impl/lobby/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "absolute_import", 
    "base_view", 
    "battle_result_view", 
    "crew", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "gsw_cards", 
    "hangar_ammunition_panel_view", 
    "hangar_view", 
    "ls_entry_point", 
    "ls_helpers", 
    "ls_vehicle_params_view", 
    "mode_selector", 
    "page", 
    "platoon", 
    "platoon_members_view", 
    "pre_battle_queue_view", 
    "reward_path_view", 
    "states", 
    "tank_setup", 
    "tooltips", 
    "vehicle_menu_easy_equip_presenter", 
    "vehicle_menu_helper", 
    "vehicles_data_providers", 
    "widgets"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.getBusinessHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### last_stand.gui.impl.lobby.getContextMenuHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### last_stand.gui.impl.lobby.getStateMachineRegistrators

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.impl.lobby.getViewSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.tank_setup (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.tooltips (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.gsw_cards (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.mode_selector (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.base_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.pre_battle_queue_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.ls_entry_point (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.states (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.vehicle_menu_helper (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.ls_vehicle_params_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.vehicle_menu_easy_equip_presenter (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.crew (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.page (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.ls_helpers (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.platoon (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.hangar_ammunition_panel_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.battle_result_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.reward_path_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.vehicles_data_providers (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.widgets (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.platoon_members_view (Runtime module namespace reference)
- last_stand.gui.impl.lobby - **IMPORTS** -> last_stand.gui.impl.lobby.hangar_view (Runtime module namespace reference)