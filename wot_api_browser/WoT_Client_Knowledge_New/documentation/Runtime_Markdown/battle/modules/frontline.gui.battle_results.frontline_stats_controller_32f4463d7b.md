# frontline.gui.battle_results.frontline_stats_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/frontline.gui.battle_results.frontline_stats_controller
- **Objects:** 27
- **Updated:** 2026-12-02 10:59:08

## Objects

### frontline.gui.battle_results.frontline_stats_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/battle_results/frontline_stats_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleResults", 
    "FrontlineBattleResultStatsCtrl", 
    "IBattleResultStatsCtrl", 
    "SoftException", 
    "absolute_import", 
    "pushNoBattleResultsDataMessage", 
    "showFrontlinePostBattleResultsWindow", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.BattleResults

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

### frontline.gui.battle_results.frontline_stats_controller.BattleResults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.BattleResults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleResults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.BattleResults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleResults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.BattleResults.results

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.BattleResults.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl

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
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl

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

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.SoftException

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

### frontline.gui.battle_results.frontline_stats_controller.pushNoBattleResultsDataMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### frontline.gui.battle_results.frontline_stats_controller.showFrontlinePostBattleResultsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

## Relationships

- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **INHERITS** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.setResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getVO (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.clear (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl - **DECLARES_PROPERTY** -> frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.BattleResults._make (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults - **DECLARES_PROPERTY** -> frontline.gui.battle_results.frontline_stats_controller.BattleResults.results (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.BattleResults._replace (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults - **DECLARES_METHOD** -> frontline.gui.battle_results.frontline_stats_controller.BattleResults._asdict (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults - **DECLARES_PROPERTY** -> frontline.gui.battle_results.frontline_stats_controller.BattleResults.reusable (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)