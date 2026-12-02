# last_stand.gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui
- **Objects:** 2
- **Updated:** 2026-12-02 11:20:25

## Objects

### last_stand.gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "GUI_NATIONS_ORDER_INDEX", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "absolute_import", 
    "battle_control", 
    "battle_hints", 
    "battle_results", 
    "game_control", 
    "hangar_presets", 
    "impl", 
    "ls_account_settings", 
    "ls_gui_constants", 
    "ls_vehicle_role_helper", 
    "prb_control", 
    "register_additional_params", 
    "scaleform", 
    "server_events", 
    "shared", 
    "sounds", 
    "vehicleComparisonKey"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.vehicleComparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui - **IMPORTS** -> last_stand.gui.scaleform (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.prb_control (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.register_additional_params (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.hangar_presets (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.sounds (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.game_control (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.battle_hints (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.battle_results (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.battle_control (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.ls_gui_constants (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.ls_vehicle_role_helper (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.shared (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.server_events (Runtime module namespace reference)
- last_stand.gui - **IMPORTS** -> last_stand.gui.impl (Runtime module namespace reference)