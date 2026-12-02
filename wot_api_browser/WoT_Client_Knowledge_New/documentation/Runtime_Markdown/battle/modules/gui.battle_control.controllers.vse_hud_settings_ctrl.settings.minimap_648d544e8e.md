# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap
- **Objects:** 3
- **Updated:** 2026-12-02 11:04:18

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/minimap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseClientModel", 
    "MinimapClientModel", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.BaseClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.MinimapClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "animationDurationPerMeter", 
    "canToggleFullMap", 
    "maximumAnimationDuration", 
    "minimumAnimationDistance", 
    "minimumAnimationDuration", 
    "showGrid"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.MinimapClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.minimap.BaseClientModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)