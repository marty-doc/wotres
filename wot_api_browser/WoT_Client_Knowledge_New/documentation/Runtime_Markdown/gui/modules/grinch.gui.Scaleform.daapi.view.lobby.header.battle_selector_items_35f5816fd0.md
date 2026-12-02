# grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items
- **Objects:** 50
- **Updated:** 2026-12-02 11:00:19

## Objects

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/header/battle_selector_items.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "GrinchItem", 
    "GrinchSquadItem", 
    "IGrinchController", 
    "ISeasonsController", 
    "ISystemMessages", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "addGrinchBattleType", 
    "addGrinchSquadType", 
    "backport", 
    "battle_selector_items", 
    "dependency"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GrinchItem__grinchCtrl", 
    "_GrinchItem__seasonsController", 
    "_GrinchItem__systemMessages", 
    "_doSelect", 
    "_update", 
    "getLargerIcon", 
    "getSmallIcon", 
    "isIgnoreSelectorNewbieRuleInMode", 
    "isInSquad", 
    "isRandomBattle", 
    "isShowActiveModeState", 
    "squadIcon"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._doSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dispatcher)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getLargerIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isIgnoreSelectorNewbieRuleInMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isInSquad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.squadIcon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchSquadItem__grinchCtrl", 
    "_GrinchSquadItem__seasonsController", 
    "_update", 
    "getSmallIcon", 
    "isIgnoreSelectorNewbieRuleInMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.isIgnoreSelectorNewbieRuleInMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getCurrentCycleID", 
    "getCurrentSeason", 
    "getSeason", 
    "hasAnySeason", 
    "isSeasonActive", 
    "isSeasonCycleActive", 
    "isWithinSeasonTime", 
    "onSeasonChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID, seasonType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.R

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

**Additional Topics:** XML and Game Configuration

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES"
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.addGrinchBattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.addGrinchSquadType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SelectorItem (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getLargerIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isRandomBattle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem._doSelect (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isInSquad (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isIgnoreSelectorNewbieRuleInMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.getSmallIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.squadIcon (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchItem.isShowActiveModeState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonCycleActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isWithinSeasonTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.hasAnySeason (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentCycleID (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.isSeasonActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getCurrentSeason (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISeasonsController.getSeason (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem - **INHERITS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items.SpecialSquadItem (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem._update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.isIgnoreSelectorNewbieRuleInMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.GrinchSquadItem.getSmallIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.proto (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.lobby.header.battle_selector_items.ISystemMessages.pushI18nMessage (Runtime class dictionary)