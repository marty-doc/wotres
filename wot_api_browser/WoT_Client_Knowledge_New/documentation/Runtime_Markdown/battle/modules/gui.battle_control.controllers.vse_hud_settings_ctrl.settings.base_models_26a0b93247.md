# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models
- **Objects:** 9
- **Updated:** 2026-12-02 11:04:17

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/base_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseClientModel", 
    "TextClientModel", 
    "_logger", 
    "_normalizeParams", 
    "absolute_import", 
    "getPveHudLogger", 
    "i18n", 
    "typing", 
    "validateTemplateKey"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getPluralText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models._normalizeParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, params)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.getPveHudLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.validateTemplateKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel._getPluralText (Runtime class dictionary)