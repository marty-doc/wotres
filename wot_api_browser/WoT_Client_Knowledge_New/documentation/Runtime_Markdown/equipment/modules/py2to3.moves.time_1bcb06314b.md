# py2to3.moves.time

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/py2to3.moves.time
- **Objects:** 18
- **Updated:** 2026-12-02 11:22:31

## Objects

### py2to3.moves.time

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/py2to3/moves/time.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "PY3", 
    "absolute_import", 
    "accept2dyear", 
    "altzone", 
    "asctime", 
    "clock", 
    "ctime", 
    "daylight", 
    "gmtime", 
    "localtime", 
    "mktime", 
    "perf_counter", 
    "sleep", 
    "strftime", 
    "strptime", 
    "struct_time", 
    "time", 
    "timezone", 
    "tzname"
  ]
}

### py2to3.moves.time.PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### py2to3.moves.time.accept2dyear

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### py2to3.moves.time.altzone

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-10800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Maps and Environment

### py2to3.moves.time.asctime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

asctime([tuple]) -> string

Convert a time tuple to a string, e.g. 'Sat Jun 06 16:26:11 1998'.
When the time tuple is not present, current time as returned by localtime()
is used.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.clock

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Client-Server Communication

### py2to3.moves.time.ctime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ctime(seconds) -> string

Convert a time in seconds since the Epoch to a string in local time.
This is equivalent to asctime(localtime(seconds)). When the time tuple is
not present, current time as returned by localtime() is used.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.daylight

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### py2to3.moves.time.gmtime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

gmtime([seconds]) -> (tm_year, tm_mon, tm_mday, tm_hour, tm_min,
                       tm_sec, tm_wday, tm_yday, tm_isdst)

Convert seconds since the Epoch to a time tuple expressing UTC (a.k.a.
GMT).  When 'seconds' is not passed in, convert the current time instead.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.localtime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

localtime([seconds]) -> (tm_year,tm_mon,tm_mday,tm_hour,tm_min,
                          tm_sec,tm_wday,tm_yday,tm_isdst)

Convert seconds since the Epoch to a time tuple expressing local time.
When 'seconds' is not passed in, convert the current time instead.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.mktime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

mktime(tuple) -> floating point number

Convert a time tuple in local time to seconds since the Epoch.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.perf_counter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Statistics and Analytics, Client-Server Communication

### py2to3.moves.time.sleep

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

### py2to3.moves.time.strftime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

strftime(format[, tuple]) -> string

Convert a time tuple to a string according to a format specification.
See the library reference manual for formatting codes. When the time tuple
is not present, current time as returned by localtime() is used.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.strptime

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

strptime(string, format) -> struct_time

Parse a string to a time tuple according to a format specification.
See the library reference manual for formatting codes (same as strftime()).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### py2to3.moves.time.struct_time

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

The time value as returned by gmtime(), localtime(), and strptime(), and
 accepted by asctime(), mktime() and strftime().  May be considered as a
 sequence of 9 integers.

 Note that several fields' values are not the same as those defined by
 the C language standard for struct tm.  For example, the value of the
 field tm_year is the actual year, not year - 1900.  See individual
 fields' descriptions for details.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "n_fields", 
    "n_sequence_fields", 
    "n_unnamed_fields", 
    "tm_hour", 
    "tm_isdst", 
    "tm_mday", 
    "tm_min", 
    "tm_mon", 
    "tm_sec", 
    "tm_wday", 
    "tm_yday", 
    "tm_year"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### py2to3.moves.time.time

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### py2to3.moves.time.timezone

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-7200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Maps and Environment

## Relationships

- py2to3.moves.time.struct_time - **INHERITS** -> __builtin__.object (Runtime class __bases__)