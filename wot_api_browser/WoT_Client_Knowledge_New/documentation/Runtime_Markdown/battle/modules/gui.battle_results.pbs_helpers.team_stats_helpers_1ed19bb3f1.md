# gui.battle_results.pbs_helpers.team_stats_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.pbs_helpers.team_stats_helpers
- **Objects:** 8
- **Updated:** 2026-12-02 11:04:32

## Objects

### gui.battle_results.pbs_helpers.team_stats_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getMileageValue", 
    "getPlayerContextMenuArgs", 
    "getStatsParamValue", 
    "hasArtilleryStrike", 
    "hasStunEfficiency", 
    "isNotPersonalBattleResult", 
    "isPersonalBattleResult", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.team_stats_helpers.getMileageValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, fields, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.team_stats_helpers.getPlayerContextMenuArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, databaseID, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.battle_results.pbs_helpers.team_stats_helpers.getStatsParamValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, fields, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.team_stats_helpers.hasArtilleryStrike

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.team_stats_helpers.hasStunEfficiency

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.team_stats_helpers.isNotPersonalBattleResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, battleResults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.pbs_helpers.team_stats_helpers.isPersonalBattleResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, battleResult)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.pbs_helpers.team_stats_helpers - **IMPORTS** -> typing (Runtime module namespace reference)