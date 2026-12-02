# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter
- **Objects:** 6
- **Updated:** 2026-12-02 11:04:18

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/progress_counter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ProgressCounterClientModel", 
    "TextClientModel", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.ProgressCounterClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getHeader", 
    "header", 
    "icon", 
    "id"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.ProgressCounterClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.ProgressCounterClientModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel._getPluralText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.ProgressCounterClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.ProgressCounterClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter.ProgressCounterClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.progress_counter - **IMPORTS** -> typing (Runtime module namespace reference)