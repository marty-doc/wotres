# calendar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/calendar
- **Objects:** 79
- **Updated:** 2026-12-02 10:57:52

## Objects

### calendar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/calendar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "Calendar", 
    "EPOCH", 
    "FRIDAY", 
    "February", 
    "HTMLCalendar", 
    "IllegalMonthError", 
    "IllegalWeekdayError", 
    "January", 
    "LocaleHTMLCalendar", 
    "LocaleTextCalendar", 
    "MONDAY", 
    "SATURDAY", 
    "SUNDAY", 
    "THURSDAY", 
    "TUESDAY", 
    "TextCalendar", 
    "TimeEncoding", 
    "WEDNESDAY", 
    "_EPOCH_ORD", 
    "_colwidth", 
    "_locale", 
    "_localized_day", 
    "_localized_month", 
    "_spacing", 
    "c", 
    "calendar", 
    "datetime", 
    "day_abbr", 
    "day_name", 
    "error", 
    "firstweekday", 
    "format", 
    "formatstring", 
    "isleap", 
    "leapdays", 
    "main", 
    "mdays", 
    "month", 
    "month_abbr", 
    "month_name", 
    "monthcalendar", 
    "monthrange", 
    "prcal", 
    "prmonth", 
    "prweek", 
    "setfirstweekday", 
    "sys", 
    "timegm", 
    "week", 
    "weekday", 
    "weekheader"
  ]
}

### calendar.Calendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "firstweekday", 
    "getfirstweekday", 
    "itermonthdates", 
    "itermonthdays", 
    "itermonthdays2", 
    "iterweekdays", 
    "monthdatescalendar", 
    "monthdays2calendar", 
    "monthdayscalendar", 
    "setfirstweekday", 
    "yeardatescalendar", 
    "yeardays2calendar", 
    "yeardayscalendar"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### calendar.Calendar.firstweekday

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.getfirstweekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.itermonthdates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.itermonthdays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.itermonthdays2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.iterweekdays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.monthdatescalendar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.monthdays2calendar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.monthdayscalendar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.setfirstweekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstweekday)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.yeardatescalendar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.yeardays2calendar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.Calendar.yeardayscalendar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.Calendar"
}

### calendar.EPOCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1970

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.FRIDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.February

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.HTMLCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "cssclasses", 
    "formatday", 
    "formatmonth", 
    "formatmonthname", 
    "formatweek", 
    "formatweekday", 
    "formatweekheader", 
    "formatyear", 
    "formatyearpage"
  ], 
  "bases": [
    "calendar.Calendar"
  ]
}

### calendar.HTMLCalendar.formatday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day, weekday)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatmonth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatmonthname

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatweek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, theweek)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatweekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatweekheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatyear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.HTMLCalendar.formatyearpage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.HTMLCalendar"
}

### calendar.IllegalMonthError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

### calendar.IllegalWeekdayError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.ValueError"
  ]
}

### calendar.January

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.LocaleHTMLCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "formatmonthname", 
    "formatweekday"
  ], 
  "bases": [
    "calendar.HTMLCalendar"
  ]
}

**Additional Topics:** Localization and Text

### calendar.LocaleHTMLCalendar.formatmonthname

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.LocaleHTMLCalendar"
}

**Additional Topics:** Localization and Text

### calendar.LocaleHTMLCalendar.formatweekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.LocaleHTMLCalendar"
}

**Additional Topics:** Localization and Text

### calendar.LocaleTextCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "formatmonthname", 
    "formatweekday"
  ], 
  "bases": [
    "calendar.TextCalendar"
  ]
}

**Additional Topics:** Localization and Text

### calendar.LocaleTextCalendar.formatmonthname

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.LocaleTextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.LocaleTextCalendar.formatweekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.LocaleTextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.MONDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.SATURDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.SUNDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.THURSDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.TUESDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.TextCalendar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "formatday", 
    "formatmonth", 
    "formatmonthname", 
    "formatweek", 
    "formatweekday", 
    "formatweekheader", 
    "formatyear", 
    "prmonth", 
    "prweek", 
    "pryear"
  ], 
  "bases": [
    "calendar.Calendar"
  ]
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day, weekday, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatmonth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatmonthname

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatweek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, theweek, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatweekday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatweekheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.formatyear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.prmonth

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.prweek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, theweek, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TextCalendar.pryear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "calendar.TextCalendar"
}

**Additional Topics:** Localization and Text

### calendar.TimeEncoding

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": []
}

### calendar.WEDNESDAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar._EPOCH_ORD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

719163

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar._colwidth

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar._localized_day

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_days", 
    "i"
  ], 
  "bases": []
}

### calendar._localized_month

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_months", 
    "i"
  ], 
  "bases": []
}

### calendar._spacing

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### calendar.c

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_firstweekday", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "calendar.TextCalendar"
}

### calendar.calendar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.error

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Inappropriate argument value (of correct type).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### calendar.firstweekday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.format

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.formatstring

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.isleap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.leapdays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (y1, y2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.main

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.month

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.monthcalendar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, year, month)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.monthrange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (year, month)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.prcal

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.prmonth

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.prweek

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, theweek, width)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.setfirstweekday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (firstweekday)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.timegm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tuple)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.week

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, theweek, width)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.weekday

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (year, month, day)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### calendar.weekheader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, width)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- calendar.LocaleTextCalendar - **INHERITS** -> calendar.TextCalendar (Runtime class __bases__)
- calendar.LocaleTextCalendar - **DECLARES_METHOD** -> calendar.LocaleTextCalendar.formatmonthname (Runtime class dictionary)
- calendar.LocaleTextCalendar - **DECLARES_METHOD** -> calendar.LocaleTextCalendar.formatweekday (Runtime class dictionary)
- calendar - **EXPOSES_RUNTIME_INSTANCE** -> calendar.TextCalendar (Instance found in module global namespace)
- calendar.LocaleHTMLCalendar - **INHERITS** -> calendar.HTMLCalendar (Runtime class __bases__)
- calendar.LocaleHTMLCalendar - **DECLARES_METHOD** -> calendar.LocaleHTMLCalendar.formatmonthname (Runtime class dictionary)
- calendar.LocaleHTMLCalendar - **DECLARES_METHOD** -> calendar.LocaleHTMLCalendar.formatweekday (Runtime class dictionary)
- calendar - **IMPORTS** -> sys (Runtime module namespace reference)
- calendar - **IMPORTS** -> datetime (Runtime module namespace reference)
- calendar.IllegalMonthError - **INHERITS** -> exceptions.ValueError (Runtime class __bases__)
- calendar - **IMPORTS** -> locale (Runtime module namespace reference)
- calendar.TextCalendar - **INHERITS** -> calendar.Calendar (Runtime class __bases__)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatmonthname (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatweekheader (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatmonth (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.prmonth (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatweekday (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatweek (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatday (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.pryear (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.formatyear (Runtime class dictionary)
- calendar.TextCalendar - **DECLARES_METHOD** -> calendar.TextCalendar.prweek (Runtime class dictionary)
- calendar.IllegalWeekdayError - **INHERITS** -> exceptions.ValueError (Runtime class __bases__)
- calendar.error - **INHERITS** -> exceptions.StandardError (Runtime class __bases__)
- calendar.HTMLCalendar - **INHERITS** -> calendar.Calendar (Runtime class __bases__)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatmonthname (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatweekheader (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatmonth (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatweekday (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatweek (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatday (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatyearpage (Runtime class dictionary)
- calendar.HTMLCalendar - **DECLARES_METHOD** -> calendar.HTMLCalendar.formatyear (Runtime class dictionary)
- calendar.Calendar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.itermonthdates (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.getfirstweekday (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.yeardayscalendar (Runtime class dictionary)
- calendar.Calendar - **DECLARES_PROPERTY** -> calendar.Calendar.firstweekday (Runtime property descriptor)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.yeardatescalendar (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.itermonthdays2 (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.monthdatescalendar (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.setfirstweekday (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.yeardays2calendar (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.monthdayscalendar (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.monthdays2calendar (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.itermonthdays (Runtime class dictionary)
- calendar.Calendar - **DECLARES_METHOD** -> calendar.Calendar.iterweekdays (Runtime class dictionary)