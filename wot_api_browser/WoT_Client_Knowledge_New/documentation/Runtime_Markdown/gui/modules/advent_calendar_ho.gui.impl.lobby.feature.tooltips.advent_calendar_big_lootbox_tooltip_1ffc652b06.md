# advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip
- **Objects:** 123
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/tooltips/advent_calendar_big_lootbox_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ADVENT_CALENDAR_TOKEN", 
    "AdventCalendarBigLootBoxTooltip", 
    "BONUS_TYPE_TO_ICON_NAME", 
    "BigLootboxTooltipModel", 
    "BonusItemViewModel", 
    "IAdventCalendarController", 
    "LootboxGroupModel", 
    "OrderedDict", 
    "ProgressionState", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_PROBABILITY_GROUPS_ORDER", 
    "_adjustProbabilityForUi", 
    "_logger", 
    "_sortBonuses", 
    "_sortGroups", 
    "_sortUiValues", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "fillStringsArray", 
    "getAccountTokensAmount", 
    "getLootBoxInfo", 
    "getQuestNeededTokensCount", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ADVENT_CALENDAR_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_AdventCalendarBigLootBoxTooltip__adventController", 
    "_AdventCalendarBigLootBoxTooltip__fillBonusModelItems", 
    "_AdventCalendarBigLootBoxTooltip__fillViewModel", 
    "_AdventCalendarBigLootBoxTooltip__getModelInfo", 
    "_AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (groupModel, groupName, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, lootBoxInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxName", 
    "getDoorsToOpenAmount", 
    "getGroups", 
    "getGroupsType", 
    "getIsPostEvent", 
    "getIsShowStatus", 
    "getState", 
    "setBoxCategory", 
    "setBoxName", 
    "setDoorsToOpenAmount", 
    "setGroups", 
    "setIsPostEvent", 
    "setIsShowStatus", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getDoorsToOpenAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroupsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsShowStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setDoorsToOpenAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsPostEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsShowStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getIconName", 
    "getType", 
    "getValue", 
    "getValueType", 
    "setIconName", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ATTACHMENTS", 
    "CUSTOMIZATIONS", 
    "GUARANTEED", 
    "HIGH_TIER_VEHICLES", 
    "HO_ITEMS", 
    "LOW_TIER_VEHICLES", 
    "RESOURCES", 
    "_initialize", 
    "getBonusItems", 
    "getBonusItemsType", 
    "getGroupName", 
    "getProbability", 
    "setBonusItems", 
    "setGroupName", 
    "setProbability"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setBonusItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "REWARD_IN_PROGRESS", 
    "REWARD_LOCKED", 
    "REWARD_RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._PROBABILITY_GROUPS_ORDER

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._adjustProbabilityForUi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (probability)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._sortBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, groupName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._sortGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip._sortUiValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.getAccountTokensAmount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.getLootBoxInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.getQuestNeededTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setIconName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValue (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getIconName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.getValueType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BonusItemViewModel.setType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.keys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iteritems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.update (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.pop (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.move_to_end (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.popitem (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.copy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.iterkeys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.fromkeys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.setdefault (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.items (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.clear (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.values (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.OrderedDict.itervalues (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ProgressionState._member_type_ (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroups (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getGroupsType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsPostEvent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getIsShowStatus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxCategory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setDoorsToOpenAmount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsPostEvent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.getBoxCategory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setGroups (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setBoxName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.BigLootboxTooltipModel.setIsShowStatus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setBonusItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setGroupName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getGroupName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getProbability (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.setProbability (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.LootboxGroupModel.getBonusItemsType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.clear (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.flags (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewSettings.model (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.tooltips.advent_calendar_big_lootbox_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)