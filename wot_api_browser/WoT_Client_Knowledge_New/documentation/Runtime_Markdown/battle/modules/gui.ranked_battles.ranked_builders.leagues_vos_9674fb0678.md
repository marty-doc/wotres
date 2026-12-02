# gui.ranked_battles.ranked_builders.leagues_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_builders.leagues_vos
- **Objects:** 7
- **Updated:** 2026-12-02 11:15:54

## Objects

### gui.ranked_battles.ranked_builders.leagues_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_builders/leagues_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "R", 
    "backport", 
    "getEfficiencyVO", 
    "getLeagueVO", 
    "getRatingVO", 
    "getStatVO", 
    "getStatsVO", 
    "ranked_formatters", 
    "shared_vos", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.leagues_vos.R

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

### gui.ranked_battles.ranked_builders.leagues_vos.getEfficiencyVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentSeasonEfficiency, currentSeasonEfficiencyDiff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.leagues_vos.getLeagueVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (leagueID, isSprinter, isTop, yearLBsize, isYearLBEnabled)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.leagues_vos.getRatingVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rating)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.leagues_vos.getStatVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, statKey, iconKey, tooltipKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_builders.leagues_vos.getStatsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (amountStepsInLeagues, amountBattlesInLeagues, amountSteps, amountBattles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_builders.leagues_vos - **IMPORTS** -> gui.ranked_battles.ranked_builders.shared_vos (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.leagues_vos - **IMPORTS** -> gui.ranked_battles.ranked_formatters (Runtime module namespace reference)