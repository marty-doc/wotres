# grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item
- **Objects:** 103
- **Updated:** 2026-12-02 11:00:29

## Objects

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/lobby/mode_selector/grinch_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "DateTimeFormatsEnum", 
    "GrinchModeSelectorItem", 
    "GrinchModeSelectorRewardID", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IPerformanceAnalyzer", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorNormalCardModel", 
    "PERFORMANCE_MAP", 
    "PREBATTLE_ACTION_NAME", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "PeriodType", 
    "R", 
    "SelectorBattleTypesUtils", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getRegionalDateTime", 
    "showGameBoardProgressionInfoView"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisabledTooltipText", 
    "_getIsDisabled", 
    "_grinchCtrl", 
    "_grinchProgressionCtrl", 
    "_isInfoIconVisible", 
    "_onInitializing", 
    "_performanceAnalyzer", 
    "_setMoreDescription", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getDisabledTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._setMoreDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ATTACHMENT_3D", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getSquadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEventPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.prbHintManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "getBattlePassState", 
    "getConditions", 
    "getDescription", 
    "getEventName", 
    "getExternalPath", 
    "getName", 
    "getPerformanceType", 
    "getRewardList", 
    "getRewardListType", 
    "getStatusActive", 
    "getStatusNotActive", 
    "getTimeLeft", 
    "getWidgetType", 
    "performance", 
    "setBattlePassState", 
    "setConditions", 
    "setDescription", 
    "setEventName", 
    "setExternalPath", 
    "setName", 
    "setRewardList", 
    "setStatusActive", 
    "setStatusNotActive", 
    "setTimeLeft", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model.ModeSelectorCardModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getBattlePassState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getExternalPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Localization and Text

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getPerformanceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusNotActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.performance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setBattlePassState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setExternalPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Localization and Text

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setRewardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusNotActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.widget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK", 
    "VERY_HIGH_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.R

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

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.getRegionalDateTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.showGameBoardProgressionInfoView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

## Relationships

- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PeriodType._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.DateTimeFormatsEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.token (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model.ModeSelectorCardModel (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.widget (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardListType (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getExternalPath (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getDescription (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setEventName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getEventName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setStatusNotActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getBattlePassState (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setConditions (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getRewardList (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setDescription (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getTimeLeft (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusNotActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getWidgetType (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setTimeLeft (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setRewardList (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getName (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getStatusActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setBattlePassState (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getConditions (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.performance (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.getPerformanceType (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel._initialize (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorNormalCardModel.setExternalPath (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.PerformanceRiskEnum._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorRewardID._member_type_ (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getDisabledTooltipText (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleClick (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.viewModel (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._onInitializing (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._setMoreDescription (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isSelectable (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem.isVisible (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.GrinchModeSelectorItem._getIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_PROPERTY** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController - **DECLARES_METHOD** -> grinch.gui.impl.lobby.mode_selector.grinch_mode_selector_item.IGrinchController.getSquadConfig (Runtime class dictionary)