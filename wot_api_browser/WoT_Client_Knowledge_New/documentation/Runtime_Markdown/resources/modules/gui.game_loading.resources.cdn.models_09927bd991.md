# gui.game_loading.resources.cdn.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/gui.game_loading.resources.cdn.models
- **Objects:** 55
- **Updated:** 2026-12-02 11:05:41

## Objects

### gui.game_loading.resources.cdn.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/cdn/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BaseConfigModel", 
    "CdnCacheDefaultsModel", 
    "CdnCacheParamsModel", 
    "ConfigModel", 
    "ConfigSequenceModel", 
    "ConfigSlideModel", 
    "ImageVfxs", 
    "LocalImageModel", 
    "LocalSequenceModel", 
    "LocalSlideModel", 
    "MIN_SLIDES_COUNT_TO_VIEW", 
    "Optional", 
    "ResMgr", 
    "SequenceCohorts", 
    "Union", 
    "_logger", 
    "datetime", 
    "generateKey", 
    "getClientLanguage", 
    "loggers", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.BaseConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.cdn.models.BaseConfigModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.BaseConfigModel"
}

### gui.game_loading.resources.cdn.models.BaseConfigModel.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.BaseConfigModel"
}

### gui.game_loading.resources.cdn.models.CdnCacheDefaultsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "minShowTimeSec", 
    "sequence", 
    "transition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "cohort", 
    "configUrl", 
    "isItemsCacheParamsReady", 
    "isReady", 
    "isServerSettingsParamsReady", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isItemsCacheParamsReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isServerSettingsParamsReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

### gui.game_loading.resources.cdn.models.CdnCacheParamsModel.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.CdnCacheParamsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.ConfigModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "enabled", 
    "sequences"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_loading.resources.cdn.models.ConfigSequenceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "cohorts", 
    "enabled", 
    "finish", 
    "isActive", 
    "minSlidesCountToView", 
    "name", 
    "order", 
    "priority", 
    "slides", 
    "start", 
    "views"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_loading.resources.cdn.models.ConfigSequenceModel.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSequenceModel"
}

### gui.game_loading.resources.cdn.models.ConfigSequenceModel.minSlidesCountToView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSequenceModel"
}

**Additional Topics:** User Interface

### gui.game_loading.resources.cdn.models.ConfigSlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_cacheKeysToUrls", 
    "_imageCacheKey", 
    "_langCode", 
    "_localizationCacheKey", 
    "convertToLocal", 
    "historyKey", 
    "image", 
    "isDownloaded", 
    "localization", 
    "urls", 
    "vfx"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_loading.resources.cdn.models.ConfigSlideModel.convertToLocal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.models.ConfigSlideModel.historyKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.models.ConfigSlideModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fileCache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.models.ConfigSlideModel.urls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.ConfigSlideModel"
}

### gui.game_loading.resources.cdn.models.ImageVfxs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DUST", 
    "FIRE", 
    "FOG", 
    "RAIN", 
    "SNOW", 
    "SUNSHINE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.ImageVfxs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.ImageVfxs"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.LocalImageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "descriptionText", 
    "imageAbsolutePath", 
    "imageRelativePath", 
    "localizationText", 
    "transition", 
    "vfx"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.LocalSequenceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "minSlidesCountToView", 
    "name", 
    "order", 
    "slides"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.LocalSequenceModel.minSlidesCountToView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.LocalSequenceModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_loading.resources.cdn.models.LocalSlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.LocalSlideModel.historyKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.resources.cdn.models.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.LocalSlideModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.MIN_SLIDES_COUNT_TO_VIEW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_loading.resources.cdn.models.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.SequenceCohorts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDefaults"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.SequenceCohorts._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.SequenceCohorts"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.SequenceCohorts.getDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.SequenceCohorts"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_loading.resources.cdn.models.datetime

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.astimezone

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tz -> convert to local time in new timezone tz

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Maps and Environment

### gui.game_loading.resources.cdn.models.datetime.combine

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

date, time -> datetime with same date and time fields

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.ctime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return ctime() style string.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.date

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return date object with same year, month and day.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.dst

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.dst(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.fromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp[, tz] -> tz's local time from POSIX timestamp.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.isoformat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[sep] -> string in ISO 8601 format, YYYY-MM-DDTHH:MM:SS[.mmmmmm][+HH:MM].

sep is used to separate the year from the time, and defaults to 'T'.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.now

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

[tz] -> new datetime with tz's local day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return datetime with new specified fields.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.strptime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

string, format -> new datetime parsed from a string (like time.strptime()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.time

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time but with tzinfo=None.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.timetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.timetz

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return time object with same time and tzinfo.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.tzname

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.tzname(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.utcfromtimestamp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

timestamp -> UTC datetime from a POSIX timestamp (like time.time()).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.utcnow

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return a new datetime representing UTC day and time.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.utcoffset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return self.tzinfo.utcoffset(self).

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.datetime.utctimetuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Return UTC time tuple, compatible with time.localtime().

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.cdn.models.datetime"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.generateKey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_loading.resources.cdn.models.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.game_loading.resources.cdn.models - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models.BaseConfigModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.BaseConfigModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.BaseConfigModel._reprArgs (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.BaseConfigModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.BaseConfigModel.toDict (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.CdnCacheParamsModel.reset (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isItemsCacheParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.CdnCacheParamsModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.CdnCacheParamsModel.isServerSettingsParamsReady (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.LocalSlideModel - **INHERITS** -> gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.LocalSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.LocalSlideModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.models - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models.ConfigModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ConfigSequenceModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ConfigSequenceModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.ConfigSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.ConfigSequenceModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.ConfigSequenceModel.isActive (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.datetime - **INHERITS** -> datetime.date (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.isoformat (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.ctime (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.replace (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.utctimetuple (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.utcoffset (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.utcnow (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.date (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.now (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.dst (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.astimezone (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.strptime (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.fromtimestamp (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.utcfromtimestamp (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.combine (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.timetuple (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.time (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.timetz (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.datetime - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.datetime.tzname (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.LocalImageModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.CdnCacheDefaultsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ImageVfxs - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ImageVfxs - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ImageVfxs - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.ImageVfxs._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.cdn.models - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models.ConfigSlideModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.ConfigSlideModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.ConfigSlideModel.convertToLocal (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.ConfigSlideModel - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.ConfigSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.ConfigSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.ConfigSlideModel.urls (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.ConfigSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.ConfigSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.resources.cdn.models - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.cdn.models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.resources.cdn.models.LocalSequenceModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.LocalSequenceModel - **DECLARES_PROPERTY** -> gui.game_loading.resources.cdn.models.LocalSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.resources.cdn.models.SequenceCohorts - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.SequenceCohorts - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.models.SequenceCohorts - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.SequenceCohorts._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.cdn.models.SequenceCohorts - **DECLARES_METHOD** -> gui.game_loading.resources.cdn.models.SequenceCohorts.getDefaults (Runtime class dictionary)