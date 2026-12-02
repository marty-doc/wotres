# advent_calendar_ho.messenger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.messenger
- **Objects:** 6
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.messenger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/messenger/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AdventCalendarHOProgressionAchievesFormatter", 
    "absolute_import", 
    "formatters", 
    "registerAdventCalendarHOQuestRewardFormatter", 
    "registerQuestRewardFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_processHOTokens", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter._processHOTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.registerAdventCalendarHOQuestRewardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.registerQuestRewardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

## Relationships

- advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter - **INHERITS** -> advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter._processHOTokens (Runtime class dictionary)
- advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- advent_calendar_ho.messenger - **IMPORTS** -> advent_calendar_ho.messenger.formatters (Runtime module namespace reference)