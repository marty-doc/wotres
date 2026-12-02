# comp7_core.gui.battle_results.components.progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_core.gui.battle_results.components.progress
- **Objects:** 21
- **Updated:** 2026-12-02 10:58:32

## Objects

### comp7_core.gui.battle_results.components.progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_results/components/progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BattlePassProgressBlock", 
    "Comp7CoreBattlePassProgressBlock", 
    "R", 
    "_POST_BATTLE_RES", 
    "absolute_import", 
    "backport"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattlePassProgressBlock__battlePass", 
    "_BattlePassProgressBlock__formatBattlePassPoints", 
    "_BattlePassProgressBlock__formatBattlePassProgress", 
    "_BattlePassProgressBlock__getChapterName", 
    "_BattlePassProgressBlock__getMissionState", 
    "_BattlePassProgressBlock__getPointsInfo", 
    "_BattlePassProgressBlock__getProgressBarType", 
    "_BattlePassProgressBlock__makePointsInfo", 
    "_BattlePassProgressBlock__makePointsList", 
    "_BattlePassProgressBlock__makeProgressAwards", 
    "_BattlePassProgressBlock__makeProgressList", 
    "_BattlePassProgressBlock__makeProgressQuestInfo", 
    "_getDescription", 
    "_getProgressDiffTooltip", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress, level, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isDone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (description, tooltip, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (needShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progress, chapter, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress, chapter, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, progress, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Missions and Objectives

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progress, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDescription", 
    "_getProgressDiffTooltip"
  ], 
  "bases": [
    "gui.battle_results.components.progress.BattlePassProgressBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getProgressDiffTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progress, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.progress.R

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

### comp7_core.gui.battle_results.components.progress._POST_BATTLE_RES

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

## Relationships

- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getDescription (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock - **INHERITS** -> gui.battle_results.components.progress.BattlePassProgressBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getProgressDiffTooltip (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getDescription (Runtime class dictionary)