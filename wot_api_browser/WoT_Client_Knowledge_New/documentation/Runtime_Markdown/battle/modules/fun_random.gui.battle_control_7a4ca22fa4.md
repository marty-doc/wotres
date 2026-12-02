# fun_random.gui.battle_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_control
- **Objects:** 13
- **Updated:** 2026-12-02 10:59:20

## Objects

### fun_random.gui.battle_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FunRandomHelpPagesBuilder", 
    "FunRandomTipsCriteria", 
    "absolute_import", 
    "arena_info", 
    "controllers", 
    "registerBattleTipCriteria", 
    "registerFunRandomBattle", 
    "registerIngameHelpPagesBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_collectHelpCtx", 
    "buildPages", 
    "isExclusive", 
    "priority"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder.isExclusive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomHelpPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.FunRandomHelpPagesBuilder"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunRandomTipsCriteria__sessionProvider", 
    "_getTipsValidator", 
    "find"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomTipsCriteria._getTipsValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.FunRandomTipsCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.FunRandomTipsCriteria.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_control.FunRandomTipsCriteria"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.registerBattleTipCriteria

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, criteriaCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.registerFunRandomBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.battle_control.registerIngameHelpPagesBuilder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_control - **IMPORTS** -> fun_random.gui.battle_control.controllers (Runtime module namespace reference)
- fun_random.gui.battle_control.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.gui.battle_control.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.battle_control - **IMPORTS** -> fun_random.gui.battle_control.arena_info (Runtime module namespace reference)
- fun_random.gui.battle_control.FunRandomTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomTipsCriteria - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomTipsCriteria - **DECLARES_METHOD** -> fun_random.gui.battle_control.FunRandomTipsCriteria.find (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomTipsCriteria - **DECLARES_METHOD** -> fun_random.gui.battle_control.FunRandomTipsCriteria._getTipsValidator (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.battle_control.FunRandomHelpPagesBuilder.priority (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.battle_control.FunRandomHelpPagesBuilder.isExclusive (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.battle_control.FunRandomHelpPagesBuilder.buildPages (Runtime class dictionary)
- fun_random.gui.battle_control.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.battle_control.FunRandomHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)