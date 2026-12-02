# gui.battle_results.templates

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.templates
- **Objects:** 8
- **Updated:** 2026-12-02 11:04:42

## Objects

### gui.battle_results.templates

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/templates/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_PASS_PROGRESS_STATS_BLOCK", 
    "CLAN_TEXT_STATS_BLOCK", 
    "COMMENDATIONS_RECEIVED_VO", 
    "CYBER_SPORT_BLOCK", 
    "DOG_TAGS_PROGRESS_STATS_BLOCK", 
    "EPIC_COMMON_STATS_BLOCK", 
    "EPIC_PERSONAL_STATS_BLOCK", 
    "EPIC_TABS_BLOCK", 
    "EPIC_TEAMS_STATS_BLOCK", 
    "MAPS_TRAINING_RESULTS_BLOCK", 
    "MULTI_TEAM_TABS_BLOCK", 
    "PRESTIGE_PROGRESS_VO", 
    "PROGRESSIVE_REWARD_VO", 
    "QUESTS_PROGRESS_STATS_BLOCK", 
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
    "REGULAR_COMMON_STATS_BLOCK", 
    "REGULAR_PERSONAL_STATS_BLOCK", 
    "REGULAR_TABS_BLOCK", 
    "REGULAR_TEAMS_STATS_BLOCK", 
    "REGULAR_TEXT_STATS_BLOCK", 
    "STRONGHOLD_BATTLE_COMMON_STATS_BLOCK", 
    "STRONGHOLD_PERSONAL_STATS_BLOCK", 
    "STRONGHOLD_TEAMS_STATS_BLOCK", 
    "TOTAL_VO_META", 
    "VEHICLE_PROGRESS_STATS_BLOCK", 
    "backport", 
    "base", 
    "cybersport", 
    "epic", 
    "fortification", 
    "maps_training", 
    "ranked_battles", 
    "regular"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.templates.BATTLE_PASS_PROGRESS_STATS_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.templates.PRESTIGE_PROGRESS_VO

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.progress.PrestigeProgressVO"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.templates.R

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

### gui.battle_results.templates.RANKED_ENABLE_ANIMATION_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsEnableAnimation"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.RANKED_RESULTS_STATE_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStateBlock"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.RANKED_RESULTS_STATUS_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsStatusBlock"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_results.templates.RANKED_SHOW_WIDGET_BLOCK

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.battle_results.templates - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsStateBlock (Instance found in module global namespace)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.ranked_battles (Runtime module namespace reference)
- gui.battle_results.templates - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.progress.PrestigeProgressVO (Instance found in module global namespace)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.regular (Runtime module namespace reference)
- gui.battle_results.templates - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsStatusBlock (Instance found in module global namespace)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.fortification (Runtime module namespace reference)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.cybersport (Runtime module namespace reference)
- gui.battle_results.templates - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.progress.BattlePassProgressBlock (Instance found in module global namespace)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.maps_training (Runtime module namespace reference)
- gui.battle_results.templates - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsShowWidgetAnimation (Instance found in module global namespace)
- gui.battle_results.templates - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.templates - **EXPOSES_RUNTIME_INSTANCE** -> gui.battle_results.components.ranked.RankedResultsEnableAnimation (Instance found in module global namespace)
- gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.epic (Runtime module namespace reference)