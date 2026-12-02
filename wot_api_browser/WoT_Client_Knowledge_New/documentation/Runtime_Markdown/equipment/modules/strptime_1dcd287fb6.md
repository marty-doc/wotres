# _strptime

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/_strptime
- **Objects:** 35
- **Updated:** 2026-12-02 10:57:12

## Objects

### _strptime

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/_strptime.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "IGNORECASE", 
    "LocaleTime", 
    "TimeRE", 
    "_CACHE_MAX_SIZE", 
    "_TimeRE_cache", 
    "_cache_lock", 
    "_calc_julian_from_U_or_W", 
    "_getlang", 
    "_regex_cache", 
    "_strptime", 
    "_strptime_time", 
    "_thread_allocate_lock", 
    "calendar", 
    "datetime_date", 
    "locale", 
    "re_compile", 
    "re_escape", 
    "time"
  ]
}

### _strptime.IGNORECASE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### _strptime.LocaleTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LocaleTime__calc_am_pm", 
    "_LocaleTime__calc_date_time", 
    "_LocaleTime__calc_month", 
    "_LocaleTime__calc_timezone", 
    "_LocaleTime__calc_weekday", 
    "_LocaleTime__pad"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### _strptime.LocaleTime._LocaleTime__calc_am_pm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.LocaleTime"
}

**Additional Topics:** Localization and Text

### _strptime.LocaleTime._LocaleTime__calc_date_time

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.LocaleTime"
}

**Additional Topics:** Localization and Text

### _strptime.LocaleTime._LocaleTime__calc_month

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.LocaleTime"
}

**Additional Topics:** Localization and Text

### _strptime.LocaleTime._LocaleTime__calc_timezone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.LocaleTime"
}

**Additional Topics:** Localization and Text, Maps and Environment

### _strptime.LocaleTime._LocaleTime__calc_weekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.LocaleTime"
}

**Additional Topics:** Localization and Text

### _strptime.LocaleTime._LocaleTime__pad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq, front)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.LocaleTime"
}

**Additional Topics:** Localization and Text

### _strptime.TimeRE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TimeRE__seqToRE", 
    "compile", 
    "pattern"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Timers and Scheduling

### _strptime.TimeRE._TimeRE__seqToRE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, to_convert, directive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.TimeRE"
}

**Additional Topics:** Timers and Scheduling

### _strptime.TimeRE.compile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, format)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.TimeRE"
}

**Additional Topics:** Timers and Scheduling

### _strptime.TimeRE.pattern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, format)

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.TimeRE"
}

**Additional Topics:** Timers and Scheduling

### _strptime._CACHE_MAX_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### _strptime._TimeRE_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "locale_time", 
      "type": "_strptime.LocaleTime"
    }
  ], 
  "class": "_strptime.TimeRE"
}

**Additional Topics:** Timers and Scheduling

### _strptime._calc_julian_from_U_or_W

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (year, week_of_year, day_of_week, week_starts_Mon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _strptime._getlang

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _strptime._strptime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _strptime._strptime_time

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _strptime._thread_allocate_lock

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _strptime.datetime_date

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

date(year, month, day) --> date object

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ctime", 
    "day", 
    "fromordinal", 
    "fromtimestamp", 
    "isocalendar", 
    "isoformat", 
    "isoweekday", 
    "max", 
    "min", 
    "month", 
    "replace", 
    "resolution", 
    "strftime", 
    "timetuple", 
    "today", 
    "toordinal", 
    "weekday", 
    "year"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _strptime.datetime_date.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

**Additional Topics:** Vehicle Customization

### _strptime.datetime_date.fromordinal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int -> date corresponding to a proleptic Gregorian ordinal.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> local date from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.isocalendar

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a 3-tuple containing ISO year, week number, and weekday.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return string in ISO 8601 format, YYYY-MM-DD.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.isoweekday

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the day of the week represented by the date.
Monday == 1 ... Sunday == 7

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.strftime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

format -> strftime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

**Additional Topics:** Vehicle Customization

### _strptime.datetime_date.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.today

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Current date or datetime:  same as self.__class__.fromtimestamp(time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.toordinal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return proleptic Gregorian ordinal.  January 1 of year 1 is day 1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.datetime_date.weekday

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return the day of the week represented by the date.
Monday == 0 ... Sunday == 6

**Attributes and Metadata (JSON):**

{
  "owner_class": "_strptime.datetime_date"
}

### _strptime.re_compile

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### _strptime.re_escape

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pattern)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- _strptime - **EXPOSES_RUNTIME_INSTANCE** -> _strptime.TimeRE (Instance found in module global namespace)
- _strptime - **IMPORTS** -> locale (Runtime module namespace reference)
- _strptime.LocaleTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _strptime.LocaleTime - **DECLARES_METHOD** -> _strptime.LocaleTime._LocaleTime__calc_am_pm (Runtime class dictionary)
- _strptime.LocaleTime - **DECLARES_METHOD** -> _strptime.LocaleTime._LocaleTime__calc_date_time (Runtime class dictionary)
- _strptime.LocaleTime - **DECLARES_METHOD** -> _strptime.LocaleTime._LocaleTime__calc_weekday (Runtime class dictionary)
- _strptime.LocaleTime - **DECLARES_METHOD** -> _strptime.LocaleTime._LocaleTime__pad (Runtime class dictionary)
- _strptime.LocaleTime - **DECLARES_METHOD** -> _strptime.LocaleTime._LocaleTime__calc_timezone (Runtime class dictionary)
- _strptime.LocaleTime - **DECLARES_METHOD** -> _strptime.LocaleTime._LocaleTime__calc_month (Runtime class dictionary)
- _strptime.TimeRE - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- _strptime.TimeRE - **DECLARES_METHOD** -> _strptime.TimeRE.compile (Runtime class dictionary)
- _strptime.TimeRE - **DECLARES_METHOD** -> _strptime.TimeRE.pattern (Runtime class dictionary)
- _strptime.TimeRE - **DECLARES_METHOD** -> _strptime.TimeRE._TimeRE__seqToRE (Runtime class dictionary)
- _strptime.datetime_date - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.isoweekday (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.replace (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.toordinal (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.isoformat (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.isocalendar (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.ctime (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.weekday (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.fromordinal (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.fromtimestamp (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.strftime (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.timetuple (Runtime class dictionary)
- _strptime.datetime_date - **DECLARES_METHOD** -> _strptime.datetime_date.today (Runtime class dictionary)
- _strptime - **IMPORTS** -> time (Runtime module namespace reference)
- _strptime - **IMPORTS** -> calendar (Runtime module namespace reference)