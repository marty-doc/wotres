# advent_calendar.gui.impl.lobby.feature.reward_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.reward_view
- **Objects:** 141
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.gui.impl.lobby.feature.reward_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/reward_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AdventCalendarSimpleTooltip", 
    "AwardDayState", 
    "BattleTokensBonus", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IAdventCalendarController", 
    "LobbyWindow", 
    "LootBoxTokensBonus", 
    "OpenDoorStatus", 
    "R", 
    "RewardBonusGrouper", 
    "RewardView", 
    "RewardViewModel", 
    "RewardWindow", 
    "RewardsBonusGroups", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowLayer", 
    "_BONUSES_ORDER", 
    "_EXCLUDED_CLASSES", 
    "_logger", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getRewardBonusPacker", 
    "isAdventAnimationEnabled", 
    "logging", 
    "openAndWaitDoor", 
    "packBonusModelAndTooltipData", 
    "partial", 
    "sortBonuses", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.AdventCalendarSimpleTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.AdventCalendarSimpleTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.AdventCalendarSimpleTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.AwardDayState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PROGRESSIONQUEST", 
    "REGULARDAY", 
    "SPECIALDAY", 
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

### advent_calendar.gui.impl.lobby.feature.reward_view.AwardDayState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.AwardDayState"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController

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

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables, Missions and Objectives

### advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow"
}

### advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow"
}

### advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow"
}

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.lootBoxID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.OpenDoorStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "OPEN_DOOR_FAILED", 
    "OPEN_DOOR_SUCCESS", 
    "OPEN_DOOR_UNDEFINED", 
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

### advent_calendar.gui.impl.lobby.feature.reward_view.OpenDoorStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.OpenDoorStatus"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.R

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

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCurrencies", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractLootBoxes", 
    "_extractProgressionCustomizations", 
    "_extractTman", 
    "_extractTokens", 
    "_goodiesCache", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._emptyExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractProgressionCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Progression and Economy, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractTman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper.group

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_finalize", 
    "_getEvents", 
    "_getRewardBonusPacker", 
    "_getSortedBonuses", 
    "_isLootBoxInBonuses", 
    "_onClose", 
    "_onLoading", 
    "_onOpenBoxes", 
    "_onRequestOpenDoor", 
    "_onSetBlur", 
    "_processServerDoorOpen", 
    "_requestOpenDoor", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._getRewardBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._getSortedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._isLootBoxInBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId, isProgressionReward, bonuses, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onOpenBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onRequestOpenDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onSetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._processServerDoorOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._requestOpenDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_initialize", 
    "getAwardDayState", 
    "getBonuses", 
    "getBonusesType", 
    "getDayId", 
    "getDoorsOpenedAm", 
    "getIsAnimationEnabled", 
    "getOpenDoorStatus", 
    "getRewardInfoPlugin", 
    "getRewardPlugin", 
    "getShowBoxesButton", 
    "onCloseBtnClick", 
    "onGoToBoxesBtnClick", 
    "onRewardsShown", 
    "onSetBlur", 
    "setAwardDayState", 
    "setBonuses", 
    "setDayId", 
    "setDoorsOpenedAm", 
    "setIsAnimationEnabled", 
    "setOpenDoorStatus", 
    "setRewardInfoPlugin", 
    "setRewardPlugin", 
    "setShowBoxesButton"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getAwardDayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getDoorsOpenedAm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getIsAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getOpenDoorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getRewardInfoPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getRewardPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getShowBoxesButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setAwardDayState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setDoorsOpenedAm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setIsAnimationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setOpenDoorStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setRewardInfoPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setRewardPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setShowBoxesButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardsBonusGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_BONUS_5X", 
    "COMPONENTS", 
    "CREDITS", 
    "CREW_BONUSES", 
    "CREW_MEMBER", 
    "DECAL", 
    "EXPERIMENTAL_EQUIPMENT", 
    "FREEXP", 
    "LOOTBOX", 
    "MENTORING_LICENSE", 
    "NONE", 
    "PREMIUM", 
    "RECERTIFICATION_FORM", 
    "RESERVE_COMBINED_EXP", 
    "RESERVE_CREDITS", 
    "RESERVE_EXP", 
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

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.RewardsBonusGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.RewardsBonusGroups"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl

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

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings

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

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.reward_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.reward_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.reward_view._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Python API and Object Model

### advent_calendar.gui.impl.lobby.feature.reward_view.getRewardBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.isAdventAnimationEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.openAndWaitDoor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar.gui.impl.lobby.feature.reward_view.sortBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.AdventCalendarSimpleTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.AdventCalendarSimpleTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.AdventCalendarSimpleTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.layoutID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.flags (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.proxy (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewSettings.model (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getShowBoxesButton (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setAwardDayState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setOpenDoorStatus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getBonusesType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setDoorsOpenedAm (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getOpenDoorStatus (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getDoorsOpenedAm (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getRewardInfoPlugin (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setRewardPlugin (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setShowBoxesButton (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getAwardDayState (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.getRewardPlugin (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setIsAnimationEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel.setRewardInfoPlugin (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardViewModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardsBonusGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardsBonusGroups - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardsBonusGroups._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.OpenDoorStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.OpenDoorStatus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.OpenDoorStatus._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.format (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.getBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.formatValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.BattleTokensBonus._getUserName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onSetBlur (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.getTooltipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._getRewardBonusPacker (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onClose (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._requestOpenDoor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onRequestOpenDoor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._onOpenBoxes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._processServerDoorOpen (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._isLootBoxInBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView._getSortedBonuses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.AwardDayState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.AwardDayState - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.AwardDayState._member_type_ (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractLootBoxes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractProgressionCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractTman (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createPopOver (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createContextMenu (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.reward_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.reward_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.reward_view - **IMPORTS** -> advent_calendar.gui.shared.events (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.reward_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)