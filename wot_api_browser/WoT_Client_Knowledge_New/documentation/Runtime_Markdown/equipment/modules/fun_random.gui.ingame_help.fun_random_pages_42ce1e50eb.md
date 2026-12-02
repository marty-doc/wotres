# fun_random.gui.ingame_help.fun_random_pages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.ingame_help.fun_random_pages
- **Objects:** 35
- **Updated:** 2026-12-02 10:59:49

## Objects

### fun_random.gui.ingame_help.fun_random_pages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/ingame_help/fun_random_pages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "DetailedHelpPagesBuilder", 
    "FunRandomHelpPagesBuilder", 
    "FunSubModesWatcher", 
    "HelpHintContext", 
    "HelpPagePriority", 
    "absolute_import", 
    "addPage", 
    "backport", 
    "hasBattleSubMode", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SUITABLE_CTX_KEYS", 
    "_buildKey", 
    "_collectHelpCtx", 
    "buildPages", 
    "collectHelpCtx", 
    "isExclusive", 
    "isSuitableForCtx", 
    "priority"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._buildKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isExclusive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isSuitableForCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder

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

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder._collectHelpCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, arenaVisitor, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.buildPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.isExclusive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.priority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder"
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.ingame_help.fun_random_pages.HelpHintContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### fun_random.gui.ingame_help.fun_random_pages.HelpPagePriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM"
  ], 
  "bases": [
    "gui.ingame_help.detailed_help_pages.HelpPagePriority"
  ]
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.addPage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### fun_random.gui.ingame_help.fun_random_pages.hasBattleSubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

## Relationships

- fun_random.gui.ingame_help.fun_random_pages.HelpHintContext - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.HelpPagePriority - **INHERITS** -> gui.ingame_help.detailed_help_pages.HelpPagePriority (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.ingame_help.fun_random_pages - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder - **INHERITS** -> gui.ingame_help.detailed_help_pages.DetailedHelpPagesBuilder (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.priority (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.isExclusive (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder.buildPages (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.FunRandomHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isSuitableForCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.buildPages (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._collectHelpCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.priority (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.collectHelpCtx (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder.isExclusive (Runtime class dictionary)
- fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder - **DECLARES_METHOD** -> fun_random.gui.ingame_help.fun_random_pages.DetailedHelpPagesBuilder._buildKey (Runtime class dictionary)