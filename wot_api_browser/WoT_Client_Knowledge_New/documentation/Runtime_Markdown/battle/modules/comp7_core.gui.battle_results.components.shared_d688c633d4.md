# comp7_core.gui.battle_results.components.shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_core.gui.battle_results.components.shared
- **Objects:** 9
- **Updated:** 2026-12-02 10:58:32

## Objects

### comp7_core.gui.battle_results.components.shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/battle_results/components/shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7CoreSortingBlock", 
    "STATS_COMP7_SORTING", 
    "SortingBlock", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.Comp7CoreSortingBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.shared.SortingBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.STATS_COMP7_SORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

statsSortingComp7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.SortingBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SortingBlock__setting", 
    "criteria", 
    "direction", 
    "getVO", 
    "setRecord", 
    "settingKey"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.SortingBlock.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.SortingBlock.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.SortingBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.SortingBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_core.gui.battle_results.components.shared.SortingBlock.settingKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- comp7_core.gui.battle_results.components.shared.Comp7CoreSortingBlock - **INHERITS** -> gui.battle_results.components.shared.SortingBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.shared.SortingBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.shared.SortingBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.shared.SortingBlock.settingKey (Runtime property descriptor)
- comp7_core.gui.battle_results.components.shared.SortingBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.shared.SortingBlock.getVO (Runtime class dictionary)
- comp7_core.gui.battle_results.components.shared.SortingBlock - **DECLARES_METHOD** -> comp7_core.gui.battle_results.components.shared.SortingBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.shared.SortingBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.shared.SortingBlock.criteria (Runtime property descriptor)
- comp7_core.gui.battle_results.components.shared.SortingBlock - **DECLARES_PROPERTY** -> comp7_core.gui.battle_results.components.shared.SortingBlock.direction (Runtime property descriptor)