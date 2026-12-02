# advent_calendar.gui.feature.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.feature.constants
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:18

## Objects

### advent_calendar.gui.feature.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/feature/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADVENT_CALENDAR_DAY_TOKEN_PREFIX", 
    "ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME", 
    "ADVENT_CALENDAR_OPEN_DOOR_TOKEN_PREFIX", 
    "ADVENT_CALENDAR_PREFIX", 
    "ADVENT_CALENDAR_PROGRESSION_QUEST", 
    "ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_POSTFIX", 
    "ADVENT_CALENDAR_QUEST_PREFIX", 
    "ADVENT_CALENDAR_QUEST_RE_PATTERN", 
    "ADVENT_CALENDAR_TOKEN", 
    "ADVENT_PRESETS_WITH_DISABLED_ANIMATION", 
    "Enum", 
    "GUARANTEED_REWARD_GROUP_NAME", 
    "GraphicsPresetSystemSettings", 
    "MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION", 
    "PROGRESSION_REWARD_TYPE_TO_ICON", 
    "RewardType", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_DAY_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:day:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_DOORS_AVAILABLE_NOTIFICATION_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

AdventCalendarDoorsAvailable

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_OPEN_DOOR_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:open

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_PROGRESSION_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:progression:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_PROGRESSION_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:progression:{id}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_QUEST_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

:open

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_QUEST_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:day:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_QUEST_RE_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:day:\d+:open

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Missions and Objectives

### advent_calendar.gui.feature.constants.ADVENT_CALENDAR_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.constants.Enum"
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.constants.Enum"
}

**Additional Topics:** User Interface

### advent_calendar.gui.feature.constants.GUARANTEED_REWARD_GROUP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guaranteed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MAX", 
    "MEDIUM", 
    "ULTRA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Graphics and Rendering, Resources and Configuration

### advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Graphics and Rendering, Resources and Configuration

### advent_calendar.gui.feature.constants.MIN_AVAILABLE_DOORS_REQUIRED_FOR_NOTIFICATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Social Features and Communication

### advent_calendar.gui.feature.constants.RewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG_LOOTBOX", 
    "CREW_MEMBER", 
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

**Additional Topics:** User Interface, Progression and Economy

### advent_calendar.gui.feature.constants.RewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.feature.constants.RewardType"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- advent_calendar.gui.feature.constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.feature.constants.Enum - **DECLARES_METHOD** -> advent_calendar.gui.feature.constants.Enum._member_type_ (Runtime class dictionary)
- advent_calendar.gui.feature.constants.Enum - **DECLARES_METHOD** -> advent_calendar.gui.feature.constants.Enum._convert (Runtime class dictionary)
- advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings - **DECLARES_METHOD** -> advent_calendar.gui.feature.constants.GraphicsPresetSystemSettings._member_type_ (Runtime class dictionary)
- advent_calendar.gui.feature.constants.RewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar.gui.feature.constants.RewardType - **DECLARES_METHOD** -> advent_calendar.gui.feature.constants.RewardType._member_type_ (Runtime class dictionary)