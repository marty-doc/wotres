# fun_random.gui.battle_results.fun_stats_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/fun_random.gui.battle_results.fun_stats_controller
- **Objects:** 44
- **Updated:** 2026-12-02 10:59:21

## Objects

### fun_random.gui.battle_results.fun_stats_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/battle_results/fun_stats_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BattleResults", 
    "FunBattleResultStatsCtrl", 
    "FunSubModesWatcher", 
    "IBattleResultStatsCtrl", 
    "SoftException", 
    "absolute_import", 
    "getEventID", 
    "pushNoBattleResultsDataMessage", 
    "showFunRandomBattleResults", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.BattleResults

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleResults(results, reusable)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.BattleResults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.BattleResults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleResults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.BattleResults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleResults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.BattleResults.results

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.BattleResults.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### fun_random.gui.battle_results.fun_stats_controller.getEventID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.battle_results.fun_stats_controller.pushNoBattleResultsDataMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### fun_random.gui.battle_results.fun_stats_controller.showFunRandomBattleResults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID, subModeImpl)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.setResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getVO (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.clear (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.getResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.fun_stats_controller.FunBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.BattleResults._make (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.fun_stats_controller.BattleResults.results (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.BattleResults._replace (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults - **DECLARES_METHOD** -> fun_random.gui.battle_results.fun_stats_controller.BattleResults._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.fun_stats_controller.BattleResults - **DECLARES_PROPERTY** -> fun_random.gui.battle_results.fun_stats_controller.BattleResults.reusable (Runtime property descriptor)
- fun_random.gui.battle_results.fun_stats_controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)