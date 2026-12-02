# gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin
- **Objects:** 62
- **Updated:** 2026-12-02 11:00:47

## Objects

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/hint_panel/hint_panel_plugin.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "HINTS_LEFT", 
    "HelpHintContext", 
    "HintData", 
    "HintPanelPlugin", 
    "HintPriority", 
    "IPlugin", 
    "LAST_DISPLAY_DAY", 
    "NUM_BATTLES", 
    "_HINT_DISPLAY_COUNT_AFTER_RESET", 
    "absolute_import", 
    "datetime", 
    "namedtuple", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HINTS_LEFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hintsLeft

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMMANDER_CAMERA", 
    "DEV_MAPS", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MECHANICS", 
    "ROLE_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

HintData(vKey, key, isKeyLong, messageLeft, messageRight, offsetX, offsetY, priority, reducedPanning, hintCtx, centeredMessage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "centeredMessage", 
    "hintCtx", 
    "isKeyLong", 
    "key", 
    "messageLeft", 
    "messageRight", 
    "offsetX", 
    "offsetY", 
    "priority", 
    "reducedPanning", 
    "vKey"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new HintData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new HintData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.centeredMessage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.hintCtx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.isKeyLong

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.key

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetX

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetY

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.priority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.reducedPanning

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.vKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_getHint", 
    "_haveHintsLeft", 
    "_shouldDelayHideTimeout", 
    "_updateBattleCounterOnUsed", 
    "_updateCounterOnBattle", 
    "_updateCounterOnStart", 
    "_updateCounterOnUsed", 
    "isSuitable", 
    "setPeriod", 
    "updateMapping"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._getHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._haveHintsLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._shouldDelayHideTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (activeHint, btnID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateBattleCounterOnUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (setting, dayCoolDown, battleCoolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnUsed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.isSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.setPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.updateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPriority

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_COMMUNICATION", 
    "DEV_MAPS", 
    "DYN_SQUAD", 
    "HELP", 
    "MAPBOX", 
    "PILLBOX", 
    "QUESTS", 
    "RADAR", 
    "RESERVES", 
    "SIEGE", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_parentObj", 
    "fini", 
    "init", 
    "parentObj", 
    "reset", 
    "setAllMarkersActive", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.parentObj

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.setAllMarkersActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.LAST_DISPLAY_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lastDisplayDay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.NUM_BATTLES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

numBattles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin._HINT_DISPLAY_COUNT_AFTER_RESET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime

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

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime"
}

### gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HelpHintContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._haveHintsLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.updateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin.isSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._shouldDelayHideTimeout (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateBattleCounterOnUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._getHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPanelPlugin._updateCounterOnBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.hintCtx (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.isKeyLong (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.vKey (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetX (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.offsetY (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.priority (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.centeredMessage (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.reducedPanning (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintData.messageRight (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.HintPriority - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.isoformat (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.ctime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utctimetuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utcoffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utcnow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.date (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.now (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.dst (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.astimezone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.strptime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.fromtimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.utcfromtimestamp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.combine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.timetuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.time (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.timetz (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.hint_panel_plugin.datetime.tzname (Runtime class dictionary)