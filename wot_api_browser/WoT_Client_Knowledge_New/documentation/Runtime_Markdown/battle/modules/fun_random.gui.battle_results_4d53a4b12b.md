# fun_random.gui.battle_results

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results
- **Objects:** 10
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "FunBattleResultsSubPresenter", 
    "FunSubModeImpl", 
    "R", 
    "STATS_FUN_RANDOM_SORTING", 
    "absolute_import", 
    "economics", 
    "fun_battle_results_sub_presenter", 
    "fun_stats_controller", 
    "packers", 
    "pbs_helpers", 
    "registerBattleResultsStatsSorting", 
    "registerBattleResultsSubPresenter", 
    "sub_presenters", 
    "tooltips"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.FunBattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createToolTip", 
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.FunBattleResultsSubPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.FunBattleResultsSubPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.FunBattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.FunBattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.battle_results.FunSubModeImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.R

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

### fun_random.gui.battle_results.STATS_FUN_RANDOM_SORTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

statsSortingFunRandom

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.registerBattleResultsStatsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, sortingKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_results.registerBattleResultsSubPresenter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModeImpl, subPresenterCls, viewCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_results.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.battle_results.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.tooltips (Runtime module namespace reference)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.sub_presenters (Runtime module namespace reference)
- fun_random.gui.battle_results.FunBattleResultsSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.FunBattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.FunBattleResultsSubPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.battle_results.FunBattleResultsSubPresenter - **DECLARES_METHOD** -> fun_random.gui.battle_results.FunBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.pbs_helpers (Runtime module namespace reference)
- fun_random.gui.battle_results.FunSubModeImpl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.economics (Runtime module namespace reference)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.fun_stats_controller (Runtime module namespace reference)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.packers (Runtime module namespace reference)
- fun_random.gui.battle_results - **IMPORTS** -> fun_random.gui.battle_results.fun_battle_results_sub_presenter (Runtime module namespace reference)