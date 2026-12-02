# advent_calendar.gui.game_control.advent_calendar_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/advent_calendar.gui.game_control.advent_calendar_controller
- **Objects:** 259
- **Updated:** 2026-12-02 10:57:18

## Objects

### advent_calendar.gui.game_control.advent_calendar_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/game_control/advent_calendar_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_POSTFIX", 
    "ADVENT_CALENDAR_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_RE_PATTERN", 
    "ADVENT_CALENDAR_TOKEN", 
    "AdventCalendarConfig", 
    "AdventCalendarController", 
    "AdventCalendarQuestsBonusGrouper", 
    "AsyncReturn", 
    "BrokenPromiseError", 
    "Configs", 
    "Event", 
    "GAME_PARAMS_KEY", 
    "IAdventCalendarController", 
    "IEventsCache", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILobbyContext", 
    "LootBoxTokensBonus", 
    "LootBoxesTooltipConfig", 
    "NotificationPriorityLevel", 
    "OPEN_DOOR_COMPLETED_TIMEOUT", 
    "QuestRewardsGroups", 
    "R", 
    "SECONDS_IN_DAY", 
    "SM_TYPE", 
    "SimpleNotifier", 
    "SystemMessages", 
    "TimeoutError", 
    "_TRACKING_CONFIGS", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "backport", 
    "dependency", 
    "first", 
    "g_clientUpdateManager", 
    "getProgressionRewardType", 
    "getQuestNeededTokensCount", 
    "logging", 
    "nextTick", 
    "re", 
    "time_utils", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:progression:{id}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_QUEST_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:open

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:day:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_QUEST_RE_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:day:\d+:open

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.ADVENT_CALENDAR_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "asDict", 
    "doorsCount", 
    "isSpecialDay", 
    "replace"
  ], 
  "bases": [
    "advent_calendar.helpers.server_settings.AdventCalendarConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.doorsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.isSpecialDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "_AdventCalendarController__eventsCache", 
    "_AdventCalendarController__filterFunc", 
    "_AdventCalendarController__getProgressionRewardQuestsOrdered", 
    "_AdventCalendarController__getTimeTillPhaseChange", 
    "_AdventCalendarController__getTimeToNextDoor", 
    "_AdventCalendarController__hangarSpace", 
    "_AdventCalendarController__isEnableChanged", 
    "_AdventCalendarController__itemsCache", 
    "_AdventCalendarController__lobbyContext", 
    "_AdventCalendarController__onConfigChanged", 
    "_AdventCalendarController__onDoorSuccessfulOpened", 
    "_AdventCalendarController__onEventsCacheSynced", 
    "_AdventCalendarController__onNotifyDoorChanged", 
    "_AdventCalendarController__onSettingsChanged", 
    "_AdventCalendarController__onTokensUpdate", 
    "_AdventCalendarController__openAdventCalendarDoor", 
    "_AdventCalendarController__startNotifiers", 
    "_AdventCalendarController__update", 
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "fini", 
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
    "onDisconnected", 
    "onLobbyInited", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "advent_calendar.skeletons.game_controller.IAdventCalendarController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__filterFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getProgressionRewardQuestsOrdered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeTillPhaseChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeToNextDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__isEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onDoorSuccessfulOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onEventsCacheSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onNotifyDoorChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__openAdventCalendarDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__startNotifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AdventCalendarQuestsBonusGrouper__goodiesCache", 
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCrewSkins", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractTokens", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._emptyExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewBook

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewSkins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCustomizations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper.group

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController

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

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus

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

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.lootBoxID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.LootBoxesTooltipConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### advent_calendar.gui.game_control.advent_calendar_controller.OPEN_DOOR_COMPLETED_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.game_control.advent_calendar_controller.R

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

### advent_calendar.gui.game_control.advent_calendar_controller.SECONDS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### advent_calendar.gui.game_control.advent_calendar_controller.TimeoutError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### advent_calendar.gui.game_control.advent_calendar_controller._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### advent_calendar.gui.game_control.advent_calendar_controller.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### advent_calendar.gui.game_control.advent_calendar_controller.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.getProgressionRewardType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### advent_calendar.gui.game_control.advent_calendar_controller.getQuestNeededTokensCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### advent_calendar.gui.game_control.advent_calendar_controller.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### advent_calendar.gui.game_control.advent_calendar_controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig - **INHERITS** -> helpers.server_settings.LootBoxesTooltipConfig (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.asDict (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxesTooltipConfig.replace (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.items (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.fini (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.init (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.clear (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **INHERITS** -> advent_calendar.skeletons.game_controller.IAdventCalendarController (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.fini (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__filterFunc (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeToNextDoor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onEventsCacheSynced (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__openAdventCalendarDoor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onTokensUpdate (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onConfigChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__isEnableChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onDisconnected (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onDoorSuccessfulOpened (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__startNotifiers (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onSettingsChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.onLobbyInited (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getTimeTillPhaseChange (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__onNotifyDoorChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarController._AdventCalendarController__getProgressionRewardQuestsOrdered (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.TimeoutError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.format (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getBox (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewSkins (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarQuestsBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getGroups (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.prefetcher (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.fini (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.questsProgress (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCompensation (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isStarted (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.start (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.waitForSync (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.stop (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.init (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.clear (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getRentAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getActions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.update (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getItemAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.QuestRewardsGroups._member_type_ (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> re (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.space (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.init (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.destroy (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isPremium (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceID (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spacePath (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.inited (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig - **INHERITS** -> advent_calendar.helpers.server_settings.AdventCalendarConfig (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.asDict (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.isSpecialDay (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig - **DECLARES_PROPERTY** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.doorsCount (Runtime property descriptor)
- advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.AdventCalendarConfig.replace (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.game_control.advent_calendar_controller.Configs - **DECLARES_METHOD** -> advent_calendar.gui.game_control.advent_calendar_controller.Configs._member_type_ (Runtime class dictionary)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- advent_calendar.gui.game_control.advent_calendar_controller - **IMPORTS** -> Event (Runtime module namespace reference)