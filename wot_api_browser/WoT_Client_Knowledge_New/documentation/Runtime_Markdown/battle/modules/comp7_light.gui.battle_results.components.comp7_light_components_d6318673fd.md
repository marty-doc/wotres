# comp7_light.gui.battle_results.components.comp7_light_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7_light.gui.battle_results.components.comp7_light_components
- **Objects:** 17
- **Updated:** 2026-12-02 10:58:37

## Objects

### comp7_light.gui.battle_results.components.comp7_light_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/battle_results/components/comp7_light_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Comp7LightSortingBlock", 
    "FairplayViolations", 
    "IsDeserterFlag", 
    "R", 
    "STATS_COMP7_LIGHT_SORTING", 
    "SortingBlock", 
    "absolute_import", 
    "backport", 
    "base", 
    "checkIfDeserter", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.Comp7LightSortingBlock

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

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AFK", 
    "AFK_NO_WARNING_MSG", 
    "BR_DESERTER", 
    "COMP7_DESERTER", 
    "COMP7_DESERTER_NO_WARNING_MSG", 
    "COMP7_LIGHT_DESERTER", 
    "DESERTER", 
    "EPIC_DESERTER", 
    "EVENT_AFK", 
    "EVENT_DESERTER", 
    "FUN_RANDOM_AFK", 
    "FUN_RANDOM_AFK_NO_WARNING_MSG", 
    "FUN_RANDOM_DESERTER", 
    "GRINCH_AFK", 
    "GRINCH_DESERTER", 
    "LS_AFK", 
    "LS_AFK_WARNING_MSG", 
    "LS_DESERTER", 
    "SUICIDE", 
    "_FairplayViolations__type2violations", 
    "_FairplayViolations__violation2type", 
    "getViolationType", 
    "getViolationsByType", 
    "setViolationType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.setViolationType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, violationName, violationType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.R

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

### comp7_light.gui.battle_results.components.comp7_light_components.STATS_COMP7_LIGHT_SORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

statsSortingComp7Light

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock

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

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.criteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.settingKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### comp7_light.gui.battle_results.components.comp7_light_components.checkIfDeserter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, fairplayViolation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- comp7_light.gui.battle_results.components.comp7_light_components.Comp7LightSortingBlock - **INHERITS** -> gui.battle_results.components.shared.SortingBlock (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag - **DECLARES_METHOD** -> comp7_light.gui.battle_results.components.comp7_light_components.IsDeserterFlag._convert (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- comp7_light.gui.battle_results.components.comp7_light_components - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.battle_results.components.comp7_light_components - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationsByType (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.setViolationType (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations - **DECLARES_METHOD** -> comp7_light.gui.battle_results.components.comp7_light_components.FairplayViolations.getViolationType (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock - **DECLARES_PROPERTY** -> comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.settingKey (Runtime property descriptor)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock - **DECLARES_METHOD** -> comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.getVO (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock - **DECLARES_METHOD** -> comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.setRecord (Runtime class dictionary)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock - **DECLARES_PROPERTY** -> comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.criteria (Runtime property descriptor)
- comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock - **DECLARES_PROPERTY** -> comp7_light.gui.battle_results.components.comp7_light_components.SortingBlock.direction (Runtime property descriptor)