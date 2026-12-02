# gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass
- **Objects:** 2
- **Updated:** 2026-12-02 11:01:27

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BattlePassFilterConsts", 
    "carousel_data_provider", 
    "tank_carousel"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.BattlePassFilterConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.carousel_data_provider (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.BattlePassFilterConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)