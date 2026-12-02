# gui.battle_results.stats_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.stats_ctrl
- **Objects:** 55
- **Updated:** 2026-12-02 11:04:42

## Objects

### gui.battle_results.stats_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/stats_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleResults", 
    "IBattleResultStatsCtrl", 
    "ViewModel", 
    "namedtuple", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.BattleResults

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.BattleResults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.BattleResults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleResults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.BattleResults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleResults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.BattleResults.results

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.BattleResults.reusable

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.stats_ctrl.BattleResults"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl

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

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.ctrlImplType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onShowResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.representativeArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.setResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, results, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.battle_results.stats_ctrl.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### gui.battle_results.stats_ctrl.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.battle_results.stats_ctrl.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.battle_results.stats_ctrl.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.battle_results.stats_ctrl.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.battle_results.stats_ctrl.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.stats_ctrl.ViewModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.battle_results.stats_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.battle_results.stats_ctrl.BattleResults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.stats_ctrl.BattleResults - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.BattleResults._make (Runtime class dictionary)
- gui.battle_results.stats_ctrl.BattleResults - **DECLARES_PROPERTY** -> gui.battle_results.stats_ctrl.BattleResults.results (Runtime property descriptor)
- gui.battle_results.stats_ctrl.BattleResults - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.BattleResults._replace (Runtime class dictionary)
- gui.battle_results.stats_ctrl.BattleResults - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.BattleResults._asdict (Runtime class dictionary)
- gui.battle_results.stats_ctrl.BattleResults - **DECLARES_PROPERTY** -> gui.battle_results.stats_ctrl.BattleResults.reusable (Runtime property descriptor)
- gui.battle_results.stats_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.stats_ctrl.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setReal (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getBool (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getMap (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getValue (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addCommand (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getViewModel (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addStringProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setArray (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setResource (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getArray (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getNumber (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addMapProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setNumber (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setView (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel.rollback (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getView (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addRealProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setMap (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setString (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getResource (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getString (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel.hold (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setBool (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel.transaction (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setViewModel (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._setValue (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._initialize (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._getReal (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel._addViewProperty (Runtime class dictionary)
- gui.battle_results.stats_ctrl.ViewModel - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.ViewModel.commit (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_PROPERTY** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- gui.battle_results.stats_ctrl.IBattleResultStatsCtrl - **DECLARES_METHOD** -> gui.battle_results.stats_ctrl.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)