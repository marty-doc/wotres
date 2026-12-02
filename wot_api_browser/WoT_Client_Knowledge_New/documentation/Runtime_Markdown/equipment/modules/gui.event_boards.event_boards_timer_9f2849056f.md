# gui.event_boards.event_boards_timer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.event_boards.event_boards_timer
- **Objects:** 24
- **Updated:** 2026-12-02 11:05:03

## Objects

### gui.event_boards.event_boards_timer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/event_boards/event_boards_timer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "FORMAT_DAY_STR", 
    "FORMAT_EMPTY_STR", 
    "FORMAT_HOUR_STR", 
    "FORMAT_MINUTE_STR", 
    "FORMAT_TODAY_STR", 
    "FORMAT_TOMORROW_STR", 
    "FORMAT_YESTERDAY_STR", 
    "_calculatePeripheryTimeHelper", 
    "_getCurrentUTCTime", 
    "_remainingTimeToEndHelper", 
    "_stringToStruct", 
    "backport", 
    "datetime", 
    "getCurrentUTCTimeTs", 
    "getDayMonthYear", 
    "getFormattedRemainingTime", 
    "getPeripheryTime", 
    "getShortTimeString", 
    "getShortTimeString_ts", 
    "getTimeStampFromDate", 
    "getTimeStatus", 
    "getUpdateStatus_ts", 
    "isCurrentTimeInPeriod", 
    "isPeriodCloseToEnd", 
    "isPeripheryActiveAtCurrentMoment", 
    "time", 
    "time_utils"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_DAY_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

day

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_EMPTY_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_HOUR_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hour

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_MINUTE_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

minute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_TODAY_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

today

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_TOMORROW_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tomorrow

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.FORMAT_YESTERDAY_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

yesterday

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer._calculatePeripheryTimeHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseTimeUTC, primeTimes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer._getCurrentUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer._remainingTimeToEndHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dtime, isRoundUp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer._stringToStruct

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getCurrentUTCTimeTs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getDayMonthYear

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getFormattedRemainingTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getPeripheryTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (primeTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getShortTimeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getShortTimeString_ts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tsDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getTimeStampFromDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getTimeStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.getUpdateStatus_ts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tsUpdateDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.isCurrentTimeInPeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strStartDate, strEndDate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.isPeriodCloseToEnd

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### gui.event_boards.event_boards_timer.isPeripheryActiveAtCurrentMoment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (primeTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

## Relationships

- gui.event_boards.event_boards_timer - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.event_boards.event_boards_timer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.event_boards.event_boards_timer - **IMPORTS** -> datetime (Runtime module namespace reference)
- gui.event_boards.event_boards_timer - **IMPORTS** -> time (Runtime module namespace reference)