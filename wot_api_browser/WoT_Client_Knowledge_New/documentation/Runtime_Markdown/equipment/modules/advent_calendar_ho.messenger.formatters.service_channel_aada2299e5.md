# advent_calendar_ho.messenger.formatters.service_channel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.messenger.formatters.service_channel
- **Objects:** 14
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.messenger.formatters.service_channel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/messenger/formatters/service_channel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AdventCalendarHOProgressionAchievesFormatter", 
    "AdventCalendarProgressionAchievesFormatter", 
    "HOInvoiceReceivedFormatter", 
    "TOY_COLLECTIONS", 
    "_getToys", 
    "absolute_import", 
    "defaultdict", 
    "g_settings", 
    "getCoinToken"
  ]
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter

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

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter._processHOTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter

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

### advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter"
}

**Additional Topics:** Platform and System Integration, Progression and Economy, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_HOInvoiceReceivedFormatter__packToys", 
    "_composeOperations", 
    "getToysString"
  ], 
  "bases": [
    "messenger.formatters.service_channel.InvoiceReceivedFormatter"
  ]
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._composeOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Missions and Objectives, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter.getToysString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter"
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel._getToys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.messenger.formatters.service_channel.defaultdict"
}

**Additional Topics:** Social Features and Communication

### advent_calendar_ho.messenger.formatters.service_channel.getCoinToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- advent_calendar_ho.messenger.formatters.service_channel.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.defaultdict - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.defaultdict.copy (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter - **INHERITS** -> messenger.formatters.service_channel.InvoiceReceivedFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter.getToysString (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._composeOperations (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.HOInvoiceReceivedFormatter._HOInvoiceReceivedFormatter__packToys (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.LootBoxAchievesFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter._processTokens (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter - **INHERITS** -> advent_calendar.messenger.formatters.service_channel.AdventCalendarProgressionAchievesFormatter (Runtime class __bases__)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter._processHOTokens (Runtime class dictionary)
- advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter - **DECLARES_METHOD** -> advent_calendar_ho.messenger.formatters.service_channel.AdventCalendarHOProgressionAchievesFormatter.getFormattedAchieves (Runtime class dictionary)