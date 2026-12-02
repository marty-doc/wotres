# advent_calendar_common.advent_calendar_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_common.advent_calendar_constants
- **Objects:** 4
- **Updated:** 2026-12-02 10:57:22

## Objects

### advent_calendar_common.advent_calendar_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/common/advent_calendar_common/advent_calendar_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADVENT_POINTS_TOKEN", 
    "DoorMarkType", 
    "GAME_PARAMS_KEY"
  ]
}

### advent_calendar_common.advent_calendar_constants.ADVENT_POINTS_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### advent_calendar_common.advent_calendar_constants.DoorMarkType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "NONE", 
    "NY_MODE", 
    "NY_START", 
    "RANGE", 
    "WDR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_common.advent_calendar_constants.GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- advent_calendar_common.advent_calendar_constants.DoorMarkType - **INHERITS** -> __builtin__.object (Runtime class __bases__)