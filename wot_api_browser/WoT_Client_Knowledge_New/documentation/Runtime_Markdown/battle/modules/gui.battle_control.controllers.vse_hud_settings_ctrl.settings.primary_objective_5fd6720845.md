# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective
- **Objects:** 11
- **Updated:** 2026-12-02 11:04:18

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/primary_objective.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "List", 
    "PrimaryObjectiveClientModel", 
    "TextClientModel", 
    "absolute_import", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "countdownSound", 
    "countdownTimer", 
    "failure", 
    "failureIcon", 
    "failureSound", 
    "getFailure", 
    "getHeader", 
    "getSubheader", 
    "getSuccess", 
    "header", 
    "id", 
    "remindSound", 
    "remindTimers", 
    "startSound", 
    "subheader", 
    "success", 
    "successIcon", 
    "successSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getPluralText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSuccess (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.PrimaryObjectiveClientModel.getFailure (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.primary_objective.List._gorg (Runtime class dictionary)