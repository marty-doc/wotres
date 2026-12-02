# advent_calendar.messenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.messenger
- **Objects:** 13
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.messenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/messenger/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AdventCalendarQuestRewardFormatter", 
    "absolute_import", 
    "formatters", 
    "registerAdventCalendarTokenQuestsSubFormatters", 
    "registerTokenQuestsSubFormatters"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter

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

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, detailRewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Progression and Economy, Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isAdventDayQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.AdventCalendarQuestRewardFormatter"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.registerAdventCalendarTokenQuestsSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### advent_calendar.messenger.registerTokenQuestsSubFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

## Relationships

- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter.getCollectedQuestFormatter (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isQuestOfThisGroup (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter.format (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._isAdventDayQuest (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getTemplateData (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._format (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleQuests (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__handleProgressionQuests (Runtime class dictionary)
- advent_calendar.messenger.AdventCalendarQuestRewardFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.AdventCalendarQuestRewardFormatter._AdventCalendarQuestRewardFormatter__getDayIdFromQuest (Runtime class dictionary)
- advent_calendar.messenger - **IMPORTS** -> advent_calendar.messenger.formatters (Runtime module namespace reference)