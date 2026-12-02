# battle_royale.gui.battle_results.templates

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.battle_results.templates
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.battle_results.templates

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_results/templates.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BR_COMMON_STATS_BLOCK", 
    "BR_PERSONAL_STATS_BLOCK", 
    "BR_TEAM_STATS_BLOCK", 
    "BR_TOTAL_VO_META", 
    "R", 
    "TEAM_ITEM_VO_META", 
    "_BATTLE_PASS_VO_META", 
    "_COMMON_VO_META", 
    "_DAILY_BONUS_FACTOR_VO_META", 
    "_FINANCIAL_BLOCK_VO_META", 
    "_FINANCIAL_PREM_BLOCK_VO_META", 
    "_PERSONAL_PLAYER_NAME_VO_META", 
    "_PERSONAL_VEHICLE_VO_META", 
    "_PERSONAL_VO_META", 
    "_RECORD", 
    "_REWARDS_VO_META", 
    "_STAT_ITEM_VO_META", 
    "_VEHICLE_STATUS_BLOCK_VO_META", 
    "absolute_import", 
    "base", 
    "components"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.templates.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### battle_royale.gui.battle_results.templates._RECORD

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

- battle_royale.gui.battle_results.templates - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- battle_royale.gui.battle_results.templates - **IMPORTS** -> battle_royale.gui.battle_results.components (Runtime module namespace reference)
- battle_royale.gui.battle_results.templates._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)