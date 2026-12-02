# advent_calendar.messenger.formatters.token_quest_subformatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.messenger.formatters.token_quest_subformatters
- **Objects:** 55
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.messenger.formatters.token_quest_subformatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/messenger/formatters/token_quest_subformatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADVENT_CALENDAR_PROGRESSION_QUEST", 
    "ADVENT_CALENDAR_QUEST_POSTFIX", 
    "ADVENT_CALENDAR_QUEST_PREFIX", 
    "AdventCalendarProgressionAchievesFormatter", 
    "AdventCalendarQuestRewardFormatter", 
    "AsyncTokenQuestsSubFormatter", 
    "IAdventCalendarController", 
    "MessageData", 
    "R", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "collectQuestRewardFormatter", 
    "dependency", 
    "g_settings", 
    "logging", 
    "re"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.ADVENT_CALENDAR_PROGRESSION_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:progression:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.ADVENT_CALENDAR_QUEST_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:open

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.ADVENT_CALENDAR_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:day:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.LootBoxAchievesFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AdventCalendarQuestRewardFormatter__COMPLETED_LAST_PROGRESSION_QUEST_TEMPLATE", 
    "_AdventCalendarQuestRewardFormatter__COMPLETED_PROGRESSION_QUEST_TEMPLATE", 
    "_AdventCalendarQuestRewardFormatter__COMPLETED_QUESTS_TEMPLATE", 
    "_AdventCalendarQuestRewardFormatter__DAY_PATTERN", 
    "_AdventCalendarQuestRewardFormatter__adventCalendarCtrl", 
    "_AdventCalendarQuestRewardFormatter__getDayIdFromQuest", 
    "_AdventCalendarQuestRewardFormatter__getTemplateData", 
    "_AdventCalendarQuestRewardFormatter__handleProgressionQuests", 
    "_AdventCalendarQuestRewardFormatter__handleQuests", 
    "_format", 
    "_isAdventDayQuest", 
    "_isQuestOfThisGroup", 
    "format", 
    "getCollectedQuestFormatter"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, detailRewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isAdventDayQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController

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

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Resources and Configuration, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Resources and Configuration, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController"
}

**Additional Topics:** Entities and Components, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.messenger.formatters.token_quest_subformatters.MessageData"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### advent_calendar.messenger.formatters.token_quest_subformatters.R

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

**Additional Topics:** XML and Game Configuration, Missions and Objectives, Resources and Configuration, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters._logger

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

**Additional Topics:** Logging and Diagnostics, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Platform and System Integration, Social Features and Communication

### advent_calendar.messenger.formatters.token_quest_subformatters.collectQuestRewardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

## Relationships

- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter.format (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._isAdventDayQuest (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._format (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.messenger.formatters.token_quest_subformatters - **IMPORTS** -> re (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.settings (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._make (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._replace (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.MessageData._asdict (Runtime class dictionary)
- advent_calendar.messenger.formatters.token_quest_subformatters.MessageData - **DECLARES_PROPERTY** -> advent_calendar.messenger.formatters.token_quest_subformatters.MessageData.data (Runtime property descriptor)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.LootBoxAchievesFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.token_quest_subformatters.AdventCalendarProgressionAchievesFormatter._processTokens (Runtime class dictionary)