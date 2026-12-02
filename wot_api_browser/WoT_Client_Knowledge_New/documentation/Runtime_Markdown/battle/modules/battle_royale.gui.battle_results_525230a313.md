# battle_royale.gui.battle_results

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.battle_results
- **Objects:** 9
- **Updated:** 2026-12-02 10:57:36

## Objects

### battle_royale.gui.battle_results

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/battle_results/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleRoyaleStatsComposer", 
    "absolute_import", 
    "components", 
    "composer", 
    "registerBRBattleResultsComposer", 
    "templates"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.ARENA_BONUS_TYPE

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

### battle_royale.gui.battle_results.BattleRoyaleStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.BattleRoyaleStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.BattleRoyaleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.BattleRoyaleStatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.BattleRoyaleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.BattleRoyaleStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.BattleRoyaleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.BattleRoyaleStatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.BattleRoyaleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.BattleRoyaleStatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.battle_results.BattleRoyaleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_royale.gui.battle_results.registerBRBattleResultsComposer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_royale.gui.battle_results - **IMPORTS** -> battle_royale.gui.battle_results.templates (Runtime module namespace reference)
- battle_royale.gui.battle_results - **IMPORTS** -> battle_royale.gui.battle_results.components (Runtime module namespace reference)
- battle_royale.gui.battle_results - **IMPORTS** -> battle_royale.gui.battle_results.composer (Runtime module namespace reference)
- battle_royale.gui.battle_results.BattleRoyaleStatsComposer - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- battle_royale.gui.battle_results.BattleRoyaleStatsComposer - **DECLARES_METHOD** -> battle_royale.gui.battle_results.BattleRoyaleStatsComposer.setResults (Runtime class dictionary)
- battle_royale.gui.battle_results.BattleRoyaleStatsComposer - **DECLARES_METHOD** -> battle_royale.gui.battle_results.BattleRoyaleStatsComposer.getVO (Runtime class dictionary)
- battle_royale.gui.battle_results.BattleRoyaleStatsComposer - **DECLARES_METHOD** -> battle_royale.gui.battle_results.BattleRoyaleStatsComposer.onShowResults (Runtime class dictionary)
- battle_royale.gui.battle_results.BattleRoyaleStatsComposer - **DECLARES_METHOD** -> battle_royale.gui.battle_results.BattleRoyaleStatsComposer.onResultsPosted (Runtime class dictionary)
- battle_royale.gui.battle_results.BattleRoyaleStatsComposer - **DECLARES_METHOD** -> battle_royale.gui.battle_results.BattleRoyaleStatsComposer.clear (Runtime class dictionary)