# gui.battle_results.templates.ranked_battles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.templates.ranked_battles
- **Objects:** 7
- **Updated:** 2026-12-02 11:04:43

## Objects

### gui.battle_results.templates.ranked_battles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/templates/ranked_battles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "R", 
    "RANKED_COMMON_STATS_BLOCK", 
    "RANKED_ENABLE_ANIMATION_BLOCK", 
    "RANKED_PERSONAL_STATS_BLOCK", 
    "RANKED_RESULTS_BLOCK", 
    "RANKED_RESULTS_STATE_BLOCK", 
    "RANKED_RESULTS_STATUS_BLOCK", 
    "RANKED_RESULTS_TEAMS_STATS_BLOCK", 
    "RANKED_SHOW_WIDGET_BLOCK", 
    "RANKED_TEAMS_STATS_BLOCK", 
    "RANKED_VEHICLE_STATS_BLOCK_VO_META", 
    "_RANKED_RESULTS_LIST_ITEM_VO_META", 
    "_RANKED_RESULTS_TEAMS_VO_META", 
    "_RANKED_RESULTS_TEAM_DATA_VO_META", 
    "_RANKED_RESULTS_TEAM_PART_DATA_VO_META", 
    "_RANK_COMMON_VO_META", 
    "_RECORD", 
    "backport", 
    "base", 
    "ranked", 
    "regular", 
    "style", 
    "text_styles", 
    "vehicles"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.ranked_battles.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.ranked_battles.RANKED_ENABLE_ANIMATION_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsEnableAnimation"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.ranked_battles.RANKED_RESULTS_STATE_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStateBlock"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.ranked_battles.RANKED_RESULTS_STATUS_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStatusBlock"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.ranked_battles.RANKED_SHOW_WIDGET_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.templates.ranked_battles._RECORD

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.templates.ranked_battles - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsStatusBlock (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.battle_results.components.ranked (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsStateBlock (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.battle_results.templates.regular (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.battle_results.components.vehicles (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.templates.ranked_battles - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsEnableAnimation (Instance found in module global namespace)
- gui.battle_results.templates.ranked_battles._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)