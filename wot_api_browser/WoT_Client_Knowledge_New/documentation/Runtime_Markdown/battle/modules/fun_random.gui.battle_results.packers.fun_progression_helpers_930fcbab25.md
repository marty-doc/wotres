# fun_random.gui.battle_results.packers.fun_progression_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.packers.fun_progression_helpers
- **Objects:** 46
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results.packers.fun_progression_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_BASE_TEMPLATE", 
    "FEP_PROGRESSION_COUNTER_ID", 
    "FEP_PROGRESSION_EXECUTOR_QUEST_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_COUNTER_ID", 
    "FEP_PROGRESSION_UNLIMITED_EXECUTOR_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "FunPbsProgressionHelper", 
    "FunPbsUnlimitedProgressionHelper", 
    "_PbsProgress", 
    "_PostbattleProgressionHelper", 
    "_START_STAGE", 
    "absolute_import", 
    "findFirst", 
    "first", 
    "listvalues", 
    "math_utils", 
    "namedtuple", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_alt_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_BASE_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{}_{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_COUNTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_counter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_EXECUTOR_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_executor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_alt_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_COUNTER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_counter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_EXECUTOR_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_executor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

FEP_progression_unlimited_trigger

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_FunPbsProgressionHelper__getActiveQuests", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, triggers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._collectProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._collectProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PbsProgress(description, isUnlimitedProgression, bonuses, previousStage, currentStage, maximumStage, previousPoints, currentPoints, maximumPoints, earnedPoints, stageRequiredCounters)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "currentPoints", 
    "currentStage", 
    "description", 
    "earnedPoints", 
    "isUnlimitedProgression", 
    "maximumPoints", 
    "maximumStage", 
    "previousPoints", 
    "previousStage", 
    "stageRequiredCounters"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PbsProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PbsProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.description

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.earnedPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.isUnlimitedProgression

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumStage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousPoints

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousStage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.stageRequiredCounters

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_PostbattleProgressionHelper__parseProgress", 
    "_TRIGGER_QUEST_ID", 
    "_altTriggers", 
    "_collectProgressionData", 
    "_countersProgress", 
    "_executors", 
    "_getBonuses", 
    "_getPoints", 
    "_hasProgress", 
    "_triggers", 
    "getProgressionData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._PostbattleProgressionHelper__parseProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression, questsProgress, questsTokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._collectProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progression, questsProgress, questsTokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers._START_STAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### fun_random.gui.battle_results.packers.fun_progression_helpers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

## Relationships

- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper - **INHERITS** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsUnlimitedProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper - **INHERITS** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers.FunPbsProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._PostbattleProgressionHelper__parseProgress (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getPoints (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._hasProgress (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper.getProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentStage (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumStage (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.description (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._make (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.currentPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._replace (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_METHOD** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.isUnlimitedProgression (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.stageRequiredCounters (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousStage (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.previousPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.bonuses (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.earnedPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.packers.fun_progression_helpers._PbsProgress.maximumPoints (Runtime property descriptor)
- fun_random.gui.battle_results.packers.fun_progression_helpers - **IMPORTS** -> math_utils (Runtime module namespace reference)
- fun_random.gui.battle_results.packers.fun_progression_helpers - **IMPORTS** -> typing (Runtime module namespace reference)