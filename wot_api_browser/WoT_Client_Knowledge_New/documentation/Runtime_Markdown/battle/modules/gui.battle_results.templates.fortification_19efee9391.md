# gui.battle_results.templates.fortification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.templates.fortification
- **Objects:** 2
- **Updated:** 2026-12-02 11:04:43

## Objects

### gui.battle_results.templates.fortification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/templates/fortification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "STRONGHOLD_BATTLE_COMMON_STATS_BLOCK", 
    "STRONGHOLD_PERSONAL_STATS_BLOCK", 
    "STRONGHOLD_TEAMS_STATS_BLOCK", 
    "STRONGHOLD_TEAM_ITEM_VO_META", 
    "STRONGHOLD_VEHICLE_STATS_BLOCK_VO_META", 
    "_RECORD", 
    "base", 
    "common", 
    "regular", 
    "style", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.templates.fortification._RECORD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.templates.fortification - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.templates.fortification - **IMPORTS** -> gui.battle_results.components.vehicles (Runtime module namespace reference)
- gui.battle_results.templates.fortification - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.templates.fortification - **IMPORTS** -> gui.battle_results.components.common (Runtime module namespace reference)
- gui.battle_results.templates.fortification._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.templates.fortification - **IMPORTS** -> gui.battle_results.templates.regular (Runtime module namespace reference)