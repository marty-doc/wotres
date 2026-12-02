# advent_calendar.gui.shared.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar.gui.shared.events
- **Objects:** 3
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.gui.shared.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/shared/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AdventCalendarEvent", 
    "HasCtxEvent", 
    "absolute_import"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### advent_calendar.gui.shared.events.AdventCalendarEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "CHANGE_BLUR_STATUS", 
    "INTRO_CLOSE_STARTED", 
    "PROGRESSION_REWARD_VIEWED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### advent_calendar.gui.shared.events.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- advent_calendar.gui.shared.events.AdventCalendarEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- advent_calendar.gui.shared.events.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)