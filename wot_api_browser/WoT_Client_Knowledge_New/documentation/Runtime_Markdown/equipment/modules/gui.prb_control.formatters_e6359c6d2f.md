# gui.prb_control.formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.formatters
- **Objects:** 35
- **Updated:** 2026-12-02 11:15:42

## Objects

### gui.prb_control.formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/formatters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "DETACHMENT_IS_NOT_SET", 
    "R", 
    "backport", 
    "datetime", 
    "getBattleSessionDetachment", 
    "getBattleSessionStartTimeString", 
    "getPrebattleDescription", 
    "getPrebattleEventName", 
    "getPrebattleFullDescription", 
    "getPrebattleLocalizedString", 
    "getPrebattleOpponents", 
    "getPrebattleOpponentsString", 
    "getPrebattleSessionName", 
    "getPrebattleStartTimeString", 
    "getStartTimeLeft", 
    "html", 
    "i18n", 
    "invites", 
    "makeLocalServerTime", 
    "makePrebattleWaitingID", 
    "messages", 
    "prb_getters", 
    "time", 
    "tooltips", 
    "unicode_literals"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.DETACHMENT_IS_NOT_SET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.prb_control.formatters.datetime

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])

The year, month and day arguments are required. tzinfo may be None, or an
instance of a tzinfo subclass. The remaining arguments may be ints or longs.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "astimezone", 
    "combine", 
    "ctime", 
    "date", 
    "dst", 
    "fromtimestamp", 
    "hour", 
    "isoformat", 
    "max", 
    "microsecond", 
    "min", 
    "minute", 
    "now", 
    "replace", 
    "resolution", 
    "second", 
    "strptime", 
    "time", 
    "timetuple", 
    "timetz", 
    "tzinfo", 
    "tzname", 
    "utcfromtimestamp", 
    "utcnow", 
    "utcoffset", 
    "utctimetuple"
  ], 
  "bases": [
    "datetime.date"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.prb_control.formatters.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.prb_control.formatters.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.datetime"
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.getBattleSessionDetachment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData, clanDBID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getBattleSessionStartTimeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (startTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=, escapeHtml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleEventName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=, escapeHtml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.prb_control.formatters.getPrebattleFullDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=, escapeHtml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleLocalizedString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleOpponents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleOpponentsString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleSessionName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=, escapeHtml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getPrebattleStartTimeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (startTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.formatters.getStartTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (startTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.formatters.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.formatters.makePrebattleWaitingID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

## Relationships

- gui.prb_control.formatters - **IMPORTS** -> gui.prb_control.formatters.tooltips (Runtime module namespace reference)
- gui.prb_control.formatters.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.isoformat (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.ctime (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.replace (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.utctimetuple (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.utcoffset (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.utcnow (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.date (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.now (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.dst (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.astimezone (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.strptime (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.fromtimestamp (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.utcfromtimestamp (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.combine (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.timetuple (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.time (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.timetz (Runtime class dictionary)
- gui.prb_control.formatters.datetime - **DECLARES_METHOD** -> gui.prb_control.formatters.datetime.tzname (Runtime class dictionary)
- gui.prb_control.formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.prb_control.formatters - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.formatters - **IMPORTS** -> gui.prb_control.formatters.invites (Runtime module namespace reference)
- gui.prb_control.formatters - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.formatters - **IMPORTS** -> helpers.html (Runtime module namespace reference)
- gui.prb_control.formatters - **IMPORTS** -> time (Runtime module namespace reference)