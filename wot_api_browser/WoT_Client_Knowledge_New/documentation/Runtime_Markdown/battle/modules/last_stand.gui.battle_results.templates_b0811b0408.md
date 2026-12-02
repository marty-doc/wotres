# last_stand.gui.battle_results.templates

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_results.templates
- **Objects:** 8
- **Updated:** 2026-12-02 11:20:31

## Objects

### last_stand.gui.battle_results.templates

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_results/templates.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "GainCreditsValueInBattleItem", 
    "LS_BATTLE_COMMON_STATS_BLOCK", 
    "LS_PERSONAL_REWARDS_BLOCK", 
    "LS_PERSONAL_REWARDS_VO_META", 
    "LS_TEAM_ITEM_VO_META", 
    "LS_TOTAL_RESULTS_BLOCK", 
    "LS_TOTAL_VO_META", 
    "QuestsProgressBlock", 
    "_RECORD", 
    "absolute_import", 
    "base", 
    "ex", 
    "regular"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.templates.GainCreditsValueInBattleItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### last_stand.gui.battle_results.templates.QuestsProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_QuestsProgressBlock__eventsCache", 
    "_QuestsProgressBlock__sortCommonQuestsFunc", 
    "_QuestsProgressBlock__sortPersonalMissions", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (aData, bData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock"
}

**Additional Topics:** Missions and Objectives

### last_stand.gui.battle_results.templates.QuestsProgressBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.battle_results.templates.QuestsProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.battle_results.templates._RECORD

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

- last_stand.gui.battle_results.templates - **IMPORTS** -> gui.battle_results.templates.regular (Runtime module namespace reference)
- last_stand.gui.battle_results.templates - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- last_stand.gui.battle_results.templates.QuestsProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- last_stand.gui.battle_results.templates.QuestsProgressBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.templates.QuestsProgressBlock.getVO (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock - **DECLARES_METHOD** -> last_stand.gui.battle_results.templates.QuestsProgressBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.templates - **IMPORTS** -> last_stand.gui.battle_results.components (Runtime module namespace reference)
- last_stand.gui.battle_results.templates._RECORD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.templates.GainCreditsValueInBattleItem - **INHERITS** -> gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)