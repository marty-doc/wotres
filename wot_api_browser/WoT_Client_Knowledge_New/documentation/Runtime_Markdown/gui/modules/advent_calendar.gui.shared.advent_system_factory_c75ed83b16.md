# advent_calendar.gui.shared.advent_system_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar.gui.shared.advent_system_factory
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.gui.shared.advent_system_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/shared/advent_system_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CALENDAR_WINDOW", 
    "CollectEventsManager", 
    "DOORS_AVAILABLE_LISTENER", 
    "PURCHASE_DIALOG_VIEW", 
    "QUEST_CALENDAR_FORMATTER", 
    "REWARD_WINDOW", 
    "absolute_import", 
    "collectCalendarWindow", 
    "collectDoorsAvailableListener", 
    "collectPurchaseDialogView", 
    "collectQuestRewardFormatter", 
    "collectRewardWindow", 
    "registerCalendarWindow", 
    "registerDoorsAvailableListener", 
    "registerPurchaseDialogView", 
    "registerQuestRewardFormatter", 
    "registerRewardWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.CALENDAR_WINDOW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addListener", 
    "handleEvent", 
    "handlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.shared.advent_system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handleEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.shared.advent_system_factory.CollectEventsManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.advent_system_factory.CollectEventsManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.DOORS_AVAILABLE_LISTENER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.PURCHASE_DIALOG_VIEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### advent_calendar.gui.shared.advent_system_factory.QUEST_CALENDAR_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.REWARD_WINDOW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### advent_calendar.gui.shared.advent_system_factory.collectCalendarWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.collectDoorsAvailableListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.collectPurchaseDialogView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.collectQuestRewardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Progression and Economy

### advent_calendar.gui.shared.advent_system_factory.collectRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### advent_calendar.gui.shared.advent_system_factory.registerCalendarWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, windowCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.registerDoorsAvailableListener

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listener)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### advent_calendar.gui.shared.advent_system_factory.registerPurchaseDialogView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, viewCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.shared.advent_system_factory.registerQuestRewardFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (formatter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration, Progression and Economy

### advent_calendar.gui.shared.advent_system_factory.registerRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (validator, viewType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

## Relationships

- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager - **DECLARES_METHOD** -> advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.addListener (Runtime class dictionary)
- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager - **DECLARES_PROPERTY** -> advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handlers (Runtime property descriptor)
- advent_calendar.gui.shared.advent_system_factory.CollectEventsManager - **DECLARES_METHOD** -> advent_calendar.gui.shared.advent_system_factory.CollectEventsManager.handleEvent (Runtime class dictionary)