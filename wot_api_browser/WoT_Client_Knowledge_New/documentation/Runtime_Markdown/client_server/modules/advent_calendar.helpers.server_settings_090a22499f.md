# advent_calendar.helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/advent_calendar.helpers.server_settings
- **Objects:** 7
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AdventCalendarConfig", 
    "absolute_import", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### advent_calendar.helpers.server_settings.AdventCalendarConfig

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### advent_calendar.helpers.server_settings.AdventCalendarConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### advent_calendar.helpers.server_settings.AdventCalendarConfig.doorsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### advent_calendar.helpers.server_settings.AdventCalendarConfig.isSpecialDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### advent_calendar.helpers.server_settings.AdventCalendarConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.helpers.server_settings.AdventCalendarConfig"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### advent_calendar.helpers.server_settings.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- advent_calendar.helpers.server_settings.AdventCalendarConfig - **INHERITS** -> advent_calendar.helpers.server_settings.AdventCalendarConfig (Runtime class __bases__)
- advent_calendar.helpers.server_settings.AdventCalendarConfig - **DECLARES_METHOD** -> advent_calendar.helpers.server_settings.AdventCalendarConfig.asDict (Runtime class dictionary)
- advent_calendar.helpers.server_settings.AdventCalendarConfig - **DECLARES_METHOD** -> advent_calendar.helpers.server_settings.AdventCalendarConfig.isSpecialDay (Runtime class dictionary)
- advent_calendar.helpers.server_settings.AdventCalendarConfig - **DECLARES_PROPERTY** -> advent_calendar.helpers.server_settings.AdventCalendarConfig.doorsCount (Runtime property descriptor)
- advent_calendar.helpers.server_settings.AdventCalendarConfig - **DECLARES_METHOD** -> advent_calendar.helpers.server_settings.AdventCalendarConfig.replace (Runtime class dictionary)