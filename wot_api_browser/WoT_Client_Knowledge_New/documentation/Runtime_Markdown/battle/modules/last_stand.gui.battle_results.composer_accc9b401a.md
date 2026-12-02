# last_stand.gui.battle_results.composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_results.composer
- **Objects:** 23
- **Updated:** 2026-12-02 11:20:30

## Objects

### last_stand.gui.battle_results.composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_results/composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "IBattleResultStatsCtrl", 
    "LastStandBattleStatsComposer", 
    "NotificationPriorityLevel", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "event_dispatcher", 
    "prbEntityProperty", 
    "showErrorMessage", 
    "templates"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "popAnimation", 
    "prbEntity", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.popAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_results.composer.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_results.composer.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_results.composer.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.battle_results.composer.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_results.composer.showErrorMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- last_stand.gui.battle_results.composer - **IMPORTS** -> last_stand.gui.battle_results.templates (Runtime module namespace reference)
- last_stand.gui.battle_results.composer.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.setResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.getVO (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onShowResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onResultsPosted (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.clear (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.prbEntity (Runtime property descriptor)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.popAnimation (Runtime class dictionary)
- last_stand.gui.battle_results.composer - **IMPORTS** -> last_stand.gui.shared.event_dispatcher (Runtime module namespace reference)
- last_stand.gui.battle_results.composer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.battle_results.composer - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.composer.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.composer.NotificationPriorityLevel - **DECLARES_METHOD** -> last_stand.gui.battle_results.composer.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- last_stand.gui.battle_results.composer - **IMPORTS** -> BigWorld (Runtime module namespace reference)