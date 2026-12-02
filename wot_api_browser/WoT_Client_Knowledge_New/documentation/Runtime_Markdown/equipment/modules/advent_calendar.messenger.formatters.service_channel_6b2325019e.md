# advent_calendar.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.messenger.formatters.service_channel
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AdventCalendarProgressionAchievesFormatter", 
    "LOOTBOX_TOKEN_PREFIX", 
    "LootBoxAchievesFormatter", 
    "absolute_import", 
    "g_settings"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.service_channel.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractAchievements", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

## Relationships

- advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.LootBoxAchievesFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens (Runtime class dictionary)
- advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._extractAchievements (Runtime class dictionary)
- advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter - **DECLARES_METHOD** -> advent_calendar.messenger.formatters.service_channel.LootBoxAchievesFormatter._processTokens (Runtime class dictionary)