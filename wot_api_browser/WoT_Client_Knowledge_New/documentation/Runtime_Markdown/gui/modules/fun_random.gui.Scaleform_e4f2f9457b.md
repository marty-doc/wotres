# fun_random.gui.Scaleform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.Scaleform
- **Objects:** 9
- **Updated:** 2026-12-02 10:59:19

## Objects

### fun_random.gui.Scaleform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/Scaleform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FUNRANDOM_ALIASES", 
    "FunRandomTooltipConstants", 
    "absolute_import", 
    "daapi", 
    "registerFunRandomScaleform", 
    "registerLifecycleHandledSubViews", 
    "registerLobbyTooltipsBuilders", 
    "registerScaleformBattlePackages", 
    "registerScaleformLobbyPackages", 
    "sf_config"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.Scaleform.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### fun_random.gui.Scaleform.FUNRANDOM_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.Scaleform.FunRandomTooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM_CALENDAR_DAY", 
    "FUN_RANDOM_MODE_SELECTOR_CALENDAR_DAY", 
    "FUN_RANDOM_REWARDS", 
    "LOBBY_TOOLTIPS_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.Scaleform.registerFunRandomScaleform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.Scaleform.registerLifecycleHandledSubViews

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subViews)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### fun_random.gui.Scaleform.registerLobbyTooltipsBuilders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (builders)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### fun_random.gui.Scaleform.registerScaleformBattlePackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, Resources and Configuration

### fun_random.gui.Scaleform.registerScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

## Relationships

- fun_random.gui.Scaleform - **IMPORTS** -> gui.Scaleform.daapi.settings.config (Runtime module namespace reference)
- fun_random.gui.Scaleform.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.gui.Scaleform.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.Scaleform - **IMPORTS** -> fun_random.gui.Scaleform.daapi (Runtime module namespace reference)
- fun_random.gui.Scaleform.FUNRANDOM_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.FunRandomTooltipConstants - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)