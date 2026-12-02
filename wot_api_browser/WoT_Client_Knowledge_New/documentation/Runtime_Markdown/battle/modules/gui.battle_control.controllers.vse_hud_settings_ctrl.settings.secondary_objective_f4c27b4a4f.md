# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective
- **Objects:** 7
- **Updated:** 2026-12-02 11:04:18

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/secondary_objective.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "SecondaryObjectiveClientModel", 
    "TextClientModel", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failureSound", 
    "getHeader", 
    "getSubheader", 
    "header", 
    "icon", 
    "id", 
    "startSound", 
    "subheader", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPluralText", 
    "_getText"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getPluralText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective.SecondaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.secondary_objective - **IMPORTS** -> typing (Runtime module namespace reference)