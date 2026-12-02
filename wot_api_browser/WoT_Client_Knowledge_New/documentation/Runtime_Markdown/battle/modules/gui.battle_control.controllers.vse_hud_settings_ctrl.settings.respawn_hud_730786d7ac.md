# gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud
- **Objects:** 11
- **Updated:** 2026-12-02 11:04:18

## Objects

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "RespawnHUDClientModel", 
    "TextClientModel", 
    "absolute_import"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "battleOverHeader", 
    "battleOverSound", 
    "battleOverSubheader", 
    "dynamicRespawnHeader", 
    "dynamicRespawnSound", 
    "dynamicRespawnSubheader", 
    "getBattleOverHeader", 
    "getBattleOverSubheader", 
    "getDynamicRespawnHeader", 
    "getDynamicRespawnSubheader", 
    "getStaticRespawnHeader", 
    "getStaticRespawnSubheader", 
    "showLivesInAlliesList", 
    "showLivesInTankPanel", 
    "staticRespawnHeader", 
    "staticRespawnSound", 
    "staticRespawnSubheader"
  ], 
  "bases": [
    "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnSubheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel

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

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getPluralText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, templateKey, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.BaseClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.TextClientModel._getPluralText (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **INHERITS** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models.TextClientModel (Runtime class __bases__)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getBattleOverSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnSubheader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getStaticRespawnHeader (Runtime class dictionary)
- gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel - **DECLARES_METHOD** -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.respawn_hud.RespawnHUDClientModel.getDynamicRespawnHeader (Runtime class dictionary)