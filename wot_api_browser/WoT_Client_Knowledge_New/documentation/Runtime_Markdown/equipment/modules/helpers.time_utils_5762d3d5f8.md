# helpers.time_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.time_utils
- **Objects:** 89
- **Updated:** 2026-12-02 11:18:21

## Objects

### helpers.time_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/time_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "ActivityIntervalsIterator", 
    "BigWorld", 
    "DAYS_IN_YEAR", 
    "DaysAvailabilityIterator", 
    "HALF_HOUR", 
    "HALF_YEAR", 
    "HOURS_IN_DAY", 
    "LOG_CURRENT_EXCEPTION", 
    "MINUTES_IN_HOUR", 
    "MS_IN_SECOND", 
    "ONE_DAY", 
    "ONE_HOUR", 
    "ONE_MINUTE", 
    "ONE_SECOND", 
    "ONE_WEEK", 
    "ONE_YEAR", 
    "Optional", 
    "QUARTER", 
    "QUARTER_HOUR", 
    "SoftException", 
    "THREE_QUARTER_HOUR", 
    "Union", 
    "WEEK_END", 
    "WEEK_START", 
    "WHOLE_DAY_INTERVAL", 
    "_ISO8601_UTC_ONLY_PATTERN", 
    "_TimeCorrector", 
    "_g_instance", 
    "_getTimestampForLocal", 
    "_getTimestampForUTC", 
    "absolute_import", 
    "calendar", 
    "datetime", 
    "getCurrentLocalServerTimestamp", 
    "getCurrentTimestamp", 
    "getDateTimeInLocal", 
    "getDateTimeInUTC", 
    "getDayTimeBoundsForLocal", 
    "getDayTimeBoundsForUTC", 
    "getDayTimeLeft", 
    "getDaysLeftDueDate", 
    "getLocalDelta", 
    "getServerGameDay", 
    "getServerRegionalDaysLeftInGameWeek", 
    "getServerRegionalTime", 
    "getServerRegionalTimeCurrentDay", 
    "getServerRegionalWeekDay", 
    "getServerTimeCurrentDay", 
    "getServerTimeDiffInLocal", 
    "getServerUTCTime", 
    "getTillTimeString", 
    "getTimeDeltaFromNow", 
    "getTimeDeltaFromNowInLocal", 
    "getTimeDeltaTillNow", 
    "getTimeForLocal", 
    "getTimeForUTC", 
    "getTimeLeftFormat", 
    "getTimeStructInLocal", 
    "getTimeStructInUTC", 
    "getTimeTodayForLocal", 
    "getTimeTodayForUTC", 
    "getTimestampByStrDate", 
    "getTimestampFromISO", 
    "getTimestampFromLocal", 
    "getTimestampFromNow", 
    "getTimestampFromUTC", 
    "isFuture", 
    "isPast", 
    "isTimeNextDay", 
    "isTimeThisDay", 
    "isToday", 
    "localToUtcDateTime", 
    "makeLocalServerDatetime", 
    "makeLocalServerTime", 
    "makeServerDatetimeFromLocal", 
    "makeServerTimeFromLocal", 
    "re", 
    "secondsToDays", 
    "secondsToHours", 
    "secondsToHoursNoDays", 
    "secondsToMS", 
    "secondsToMinutes", 
    "secondsToMinutesNoHours", 
    "setTimeCorrection", 
    "time", 
    "timestampToISO", 
    "utcToLocalDatetime"
  ]
}

### helpers.time_utils.ActivityIntervalsIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ActivityIntervalsIterator__trySearchValidTimeInterval", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.time_utils.ActivityIntervalsIterator._ActivityIntervalsIterator__trySearchValidTimeInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.time_utils.ActivityIntervalsIterator"
}

### helpers.time_utils.ActivityIntervalsIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.time_utils.ActivityIntervalsIterator"
}

### helpers.time_utils.DAYS_IN_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

365

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.DaysAvailabilityIterator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkIntervals", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.time_utils.DaysAvailabilityIterator._checkIntervals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeStamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.time_utils.DaysAvailabilityIterator"
}

### helpers.time_utils.DaysAvailabilityIterator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.time_utils.DaysAvailabilityIterator"
}

### helpers.time_utils.HALF_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.HALF_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15811200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.HOURS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.time_utils.MINUTES_IN_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.MS_IN_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_WEEK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

604800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.ONE_YEAR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31536000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.QUARTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.QUARTER_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

900

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### helpers.time_utils.THREE_QUARTER_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2700

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.WEEK_END

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils.WEEK_START

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### helpers.time_utils._TimeCorrector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TimeCorrector__loginDelta", 
    "_evalTimeCorrection", 
    "serverRegionalTime", 
    "serverUTCTime", 
    "timeCorrection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.time_utils._TimeCorrector._TimeCorrector__loginDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._TimeCorrector._evalTimeCorrection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverUTCTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._TimeCorrector.serverRegionalTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.time_utils._TimeCorrector"
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils._TimeCorrector.serverUTCTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.time_utils._TimeCorrector"
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils._TimeCorrector.timeCorrection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_TimeCorrector__serverLoginUTCTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TimeCorrector__clientLoginTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "helpers.time_utils._TimeCorrector"
}

### helpers.time_utils._getTimestampForLocal

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils._getTimestampForUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getCurrentLocalServerTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getCurrentTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getDateTimeInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getDateTimeInUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getDayTimeBoundsForLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getDayTimeBoundsForUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getDayTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getDaysLeftDueDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getLocalDelta

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getServerGameDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerRegionalDaysLeftInGameWeek

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerRegionalTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerRegionalTimeCurrentDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerRegionalWeekDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerTimeCurrentDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerTimeDiffInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.getTillTimeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeDeltaFromNow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeDeltaFromNowInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeDeltaTillNow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeForLocal

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeForUTC

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeLeftFormat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeStructInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeStructInUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeTodayForLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hour=0, minute=0, second=0, microsecond=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimeTodayForUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hour=0, minute=0, second=0, microsecond=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimestampByStrDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateStr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimestampFromISO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeISO)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimestampFromLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStructInLocal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimestampFromNow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.getTimestampFromUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeStructInUTC)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.isFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.isPast

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.isTimeNextDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.isTimeThisDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.isToday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.localToUtcDateTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateTimeInLocal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.makeLocalServerDatetime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverDatetime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.makeServerDatetimeFromLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (localDatetime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.makeServerTimeFromLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (localTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.time_utils.secondsToDays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.secondsToHours

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.secondsToHoursNoDays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.secondsToMS

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.secondsToMinutes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.secondsToMinutesNoHours

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.setTimeCorrection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverUTCTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.timestampToISO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.time_utils.utcToLocalDatetime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateTimeInUTC)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.time_utils - **IMPORTS** -> datetime (Runtime module namespace reference)
- helpers.time_utils - **IMPORTS** -> calendar (Runtime module namespace reference)
- helpers.time_utils.ActivityIntervalsIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.time_utils.ActivityIntervalsIterator - **DECLARES_METHOD** -> helpers.time_utils.ActivityIntervalsIterator._ActivityIntervalsIterator__trySearchValidTimeInterval (Runtime class dictionary)
- helpers.time_utils.ActivityIntervalsIterator - **DECLARES_METHOD** -> helpers.time_utils.ActivityIntervalsIterator.next (Runtime class dictionary)
- helpers.time_utils - **IMPORTS** -> re (Runtime module namespace reference)
- helpers.time_utils._TimeCorrector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.time_utils._TimeCorrector - **DECLARES_PROPERTY** -> helpers.time_utils._TimeCorrector.timeCorrection (Runtime property descriptor)
- helpers.time_utils._TimeCorrector - **DECLARES_METHOD** -> helpers.time_utils._TimeCorrector._evalTimeCorrection (Runtime class dictionary)
- helpers.time_utils._TimeCorrector - **DECLARES_METHOD** -> helpers.time_utils._TimeCorrector._TimeCorrector__loginDelta (Runtime class dictionary)
- helpers.time_utils._TimeCorrector - **DECLARES_PROPERTY** -> helpers.time_utils._TimeCorrector.serverUTCTime (Runtime property descriptor)
- helpers.time_utils._TimeCorrector - **DECLARES_PROPERTY** -> helpers.time_utils._TimeCorrector.serverRegionalTime (Runtime property descriptor)
- helpers.time_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.time_utils - **EXPOSES_RUNTIME_INSTANCE** -> helpers.time_utils._TimeCorrector (Instance found in module global namespace)
- helpers.time_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.time_utils.DaysAvailabilityIterator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.time_utils.DaysAvailabilityIterator - **DECLARES_METHOD** -> helpers.time_utils.DaysAvailabilityIterator._checkIntervals (Runtime class dictionary)
- helpers.time_utils.DaysAvailabilityIterator - **DECLARES_METHOD** -> helpers.time_utils.DaysAvailabilityIterator.next (Runtime class dictionary)
- helpers.time_utils - **IMPORTS** -> time (Runtime module namespace reference)