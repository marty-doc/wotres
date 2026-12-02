# comp7.gui.battle_results

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.battle_results
- **Objects:** 5
- **Updated:** 2026-12-02 10:58:03

## Objects

### comp7.gui.battle_results

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/battle_results/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "STATS_COMP7_SORTING", 
    "STATS_COMP7_SPECIAL_SORTING", 
    "absolute_import", 
    "components", 
    "composer", 
    "registerBattleResultsStatsSorting", 
    "reusable", 
    "templates"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.battle_results.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.battle_results.STATS_COMP7_SORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

statsSortingComp7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.battle_results.STATS_COMP7_SPECIAL_SORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

statsSortingComp7Special

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### comp7.gui.battle_results.registerBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, sortingKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- comp7.gui.battle_results - **IMPORTS** -> comp7.gui.battle_results.templates (Runtime module namespace reference)
- comp7.gui.battle_results - **IMPORTS** -> comp7.gui.battle_results.composer (Runtime module namespace reference)
- comp7.gui.battle_results - **IMPORTS** -> comp7.gui.battle_results.components (Runtime module namespace reference)
- comp7.gui.battle_results - **IMPORTS** -> comp7.gui.battle_results.reusable (Runtime module namespace reference)