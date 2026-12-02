# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list
- **Objects:** 3
- **Updated:** 2026-12-02 11:04:17

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/ally_list.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AllyListClientModel", 
    "BaseClientModel", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.AllyListClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "highlightElite", 
    "showFrags", 
    "showVehicleTypeIcon"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.BaseClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.BaseClientModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.ally_list.AllyListClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)