# gui.battle_results.components.epic

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.components.epic
- **Objects:** 15
- **Updated:** 2026-12-02 11:04:27

## Objects

### gui.battle_results.components.epic

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/epic.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleModificationItem", 
    "FLBattleTypeDescription", 
    "R", 
    "StrBattleModificationItem", 
    "backport", 
    "base"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.ARENA_BONUS_TYPE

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

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.BattleModificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert", 
    "arenaBonusTypes"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.BattleModificationItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.BattleModificationItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FLBattleTypeDescription__getDescription", 
    "_FLBattleTypeDescription__getRI", 
    "_FLBattleTypeDescription__getRS", 
    "getBattleTypeIconPath", 
    "getDescription", 
    "getShortDescription", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (descriptionType, reservesModifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription.getBattleTypeIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=, sizeFolder=c_136x136)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.epic.FLBattleTypeDescription.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription.getShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.FLBattleTypeDescription.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (reservesModifier=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.FLBattleTypeDescription"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.StrBattleModificationItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.epic.BattleModificationItem"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### gui.battle_results.components.epic.StrBattleModificationItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.epic.StrBattleModificationItem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.epic.BattleModificationItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.epic.BattleModificationItem - **DECLARES_METHOD** -> gui.battle_results.components.epic.BattleModificationItem._convert (Runtime class dictionary)
- gui.battle_results.components.epic.StrBattleModificationItem - **INHERITS** -> gui.battle_results.components.epic.BattleModificationItem (Runtime class __bases__)
- gui.battle_results.components.epic.StrBattleModificationItem - **DECLARES_METHOD** -> gui.battle_results.components.epic.StrBattleModificationItem._convert (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription.getShortDescription (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRI (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getDescription (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription.getDescription (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription.getTitle (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription.getBattleTypeIconPath (Runtime class dictionary)
- gui.battle_results.components.epic.FLBattleTypeDescription - **DECLARES_METHOD** -> gui.battle_results.components.epic.FLBattleTypeDescription._FLBattleTypeDescription__getRS (Runtime class dictionary)
- gui.battle_results.components.epic - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.epic - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)