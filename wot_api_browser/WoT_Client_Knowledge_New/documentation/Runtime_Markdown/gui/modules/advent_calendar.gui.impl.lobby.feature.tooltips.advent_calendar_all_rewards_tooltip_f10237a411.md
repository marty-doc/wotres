# advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip
- **Objects:** 75
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/tooltips/advent_calendar_all_rewards_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "AdventCalendarAllRewardsTooltip", 
    "AllRewardsTooltipViewModel", 
    "BonusItemViewModel", 
    "IAdventCalendarController", 
    "PROGRESSION_REWARD_TYPE_TO_ICON", 
    "QuestRewardsGroups", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_QUEST_REWARDS_GROUPS_ORDER", 
    "_rewardsGroupsSortOrder", 
    "absolute_import", 
    "dependency", 
    "fillStringsArray"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_AdventCalendarAllRewardsTooltip__adventCalendarController", 
    "_AdventCalendarAllRewardsTooltip__processRewardGroups", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardGroups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getRewards", 
    "getRewardsType", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BOOSTERS", 
    "CREW_BONUSES_OR_X5", 
    "CURRENCIES_AND_PREMIUM", 
    "CUSTOMIZATIONS", 
    "EXPERIMENTAL_EQUIPMENT_AND_COMPONENTS", 
    "PROGRESSION_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip._rewardsGroupsSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setIconName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getIconName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.getValueType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.BonusItemViewModel.setType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.QuestRewardsGroups._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AdventCalendarAllRewardsTooltip._AdventCalendarAllRewardsTooltip__processRewardGroups (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.flags (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewSettings.model (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.setRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewardsType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip.AllRewardsTooltipViewModel.getRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.tooltips.advent_calendar_all_rewards_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)