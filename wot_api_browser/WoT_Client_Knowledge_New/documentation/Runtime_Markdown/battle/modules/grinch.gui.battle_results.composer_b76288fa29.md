# grinch.gui.battle_results.composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch.gui.battle_results.composer
- **Objects:** 16
- **Updated:** 2026-12-02 11:00:23

## Objects

### grinch.gui.battle_results.composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/battle_results/composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleResult", 
    "GrinchBattleStatsComposer", 
    "RegularStatsComposer", 
    "absolute_import", 
    "namedtuple", 
    "showGrinchResultsView"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.BattleResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleResult(results, reusable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.BattleResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.BattleResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.BattleResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.BattleResult.results

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.BattleResult.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.RegularStatsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.RegularStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.RegularStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.battle_results.composer.RegularStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.battle_results.composer.showGrinchResultsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- grinch.gui.battle_results.composer.GrinchBattleStatsComposer - **INHERITS** -> gui.battle_results.composer.RegularStatsComposer (Runtime class __bases__)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.GrinchBattleStatsComposer.setResults (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.GrinchBattleStatsComposer.getVO (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onShowResults (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onResultsPosted (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_results.composer.BattleResult - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.BattleResult._make (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult - **DECLARES_PROPERTY** -> grinch.gui.battle_results.composer.BattleResult.results (Runtime property descriptor)
- grinch.gui.battle_results.composer.BattleResult - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.BattleResult._replace (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.BattleResult._asdict (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult - **DECLARES_PROPERTY** -> grinch.gui.battle_results.composer.BattleResult.reusable (Runtime property descriptor)
- grinch.gui.battle_results.composer.RegularStatsComposer - **INHERITS** -> gui.battle_results.composer.StatsComposer (Runtime class __bases__)
- grinch.gui.battle_results.composer.RegularStatsComposer - **DECLARES_METHOD** -> grinch.gui.battle_results.composer.RegularStatsComposer.onResultsPosted (Runtime class dictionary)