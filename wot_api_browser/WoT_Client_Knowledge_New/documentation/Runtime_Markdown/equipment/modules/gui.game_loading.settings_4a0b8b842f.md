# gui.game_loading.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.settings
- **Objects:** 48
- **Updated:** 2026-12-02 11:05:42

## Objects

### gui.game_loading.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "CdnCacheDefaultsModel", 
    "ContentState", 
    "DEFAULT_LOGIN_NEXT_SLIDE_DURATION", 
    "DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC", 
    "DEFAULT_SLIDE_DURATION", 
    "DEFAULT_SLIDE_TRANSITION_DURATION", 
    "DEFAULT_TAG", 
    "GameLoadingSettings", 
    "ImageVfxs", 
    "ImageViewSettingsModel", 
    "InfoStyles", 
    "LoadingMilestoneModel", 
    "LoadingTypes", 
    "LocalSequenceModel", 
    "LocalSlideModel", 
    "LogoModel", 
    "Milestones", 
    "MilestonesTypes", 
    "ProgressSettingsModel", 
    "SequenceOrders", 
    "SoftException", 
    "StatusTextModel", 
    "_logger", 
    "getClientLanguage", 
    "loggers", 
    "makeString", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.CdnCacheDefaultsModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ContentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "INVISIBLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ContentState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.ContentState"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ContentState.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.ContentState"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.DEFAULT_LOGIN_NEXT_SLIDE_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.DEFAULT_SLIDE_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.DEFAULT_SLIDE_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.DEFAULT_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ageRatingPath", 
    "_getAgeRatingPath", 
    "_getLoadingTypeSection", 
    "_getStateViewSettings", 
    "_lang", 
    "_settings", 
    "getCdnCacheDefaults", 
    "getClientLoadingStateViewSettings", 
    "getLoginNextSlideDuration", 
    "getLoginStateViewSettings", 
    "getLogos", 
    "getPlayerLoadingStateViewSettings", 
    "getProgressMilestones", 
    "getProgressSettingsByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings._getAgeRatingPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** File System and Packages, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings._getLoadingTypeSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.game_loading.settings.GameLoadingSettings._getStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getCdnCacheDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getClientLoadingStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getLoginNextSlideDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getLoginStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getLogos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getPlayerLoadingStateViewSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getProgressMilestones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.GameLoadingSettings.getProgressSettingsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadingType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.GameLoadingSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ImageVfxs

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ImageVfxs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.ImageVfxs"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ImageViewSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.InfoStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CHINA", 
    "DEFAULT", 
    "KOREA", 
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

**Additional Topics:** Vehicle Customization, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.InfoStyles._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.InfoStyles"
}

**Additional Topics:** Vehicle Customization, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LoadingMilestoneModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "forceApply", 
    "name", 
    "percent", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LoadingTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLIENT", 
    "PLAYER", 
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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LoadingTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.LoadingTypes"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LocalSequenceModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LocalSequenceModel.minSlidesCountToView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.settings.LocalSequenceModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LocalSlideModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LocalSlideModel.historyKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.settings.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LocalSlideModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.LogoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "info", 
    "infoStyle", 
    "showCopyright", 
    "showVersion", 
    "transition", 
    "type"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.Milestones"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.MilestonesTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT", 
    "STANDARD", 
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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.MilestonesTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.MilestonesTypes"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.ProgressSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "limitPercent", 
    "minTickTimeSec", 
    "startPercent", 
    "ticksInProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.SequenceOrders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "RANDOM", 
    "SUBSEQUENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.SequenceOrders._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.settings.SequenceOrders"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.StatusTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "text"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Resources and Configuration

### gui.game_loading.settings._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Resources and Configuration, XML and Game Configuration

### gui.game_loading.settings.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_loading.settings.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.game_loading.settings - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.settings.SequenceOrders - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.SequenceOrders - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.settings.SequenceOrders - **DECLARES_METHOD** -> gui.game_loading.settings.SequenceOrders._member_type_ (Runtime class dictionary)
- gui.game_loading.settings.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.Milestones - **DECLARES_METHOD** -> gui.game_loading.settings.Milestones._member_type_ (Runtime class dictionary)
- gui.game_loading.settings.LoadingMilestoneModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.LocalSlideModel - **INHERITS** -> gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.settings.LocalSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.settings.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.settings.LocalSlideModel - **DECLARES_METHOD** -> gui.game_loading.settings.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.settings.ImageViewSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.LogoModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.settings.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.game_loading.settings.LoadingTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.LoadingTypes - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.LoadingTypes - **DECLARES_METHOD** -> gui.game_loading.settings.LoadingTypes._member_type_ (Runtime class dictionary)
- gui.game_loading.settings.ProgressSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.ContentState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.settings.ContentState - **DECLARES_METHOD** -> gui.game_loading.settings.ContentState._member_type_ (Runtime class dictionary)
- gui.game_loading.settings.ContentState - **DECLARES_METHOD** -> gui.game_loading.settings.ContentState.values (Runtime class dictionary)
- gui.game_loading.settings.LocalSequenceModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.LocalSequenceModel - **DECLARES_PROPERTY** -> gui.game_loading.settings.LocalSequenceModel.minSlidesCountToView (Runtime property descriptor)
- gui.game_loading.settings.StatusTextModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.settings.CdnCacheDefaultsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.InfoStyles - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.InfoStyles - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.InfoStyles - **DECLARES_METHOD** -> gui.game_loading.settings.InfoStyles._member_type_ (Runtime class dictionary)
- gui.game_loading.settings.ImageVfxs - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.ImageVfxs - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.ImageVfxs - **DECLARES_METHOD** -> gui.game_loading.settings.ImageVfxs._member_type_ (Runtime class dictionary)
- gui.game_loading.settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.settings.GameLoadingSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getProgressMilestones (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getCdnCacheDefaults (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getPlayerLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getLogos (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getClientLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings._getLoadingTypeSection (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getProgressSettingsByType (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings._getStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getLoginNextSlideDuration (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings._getAgeRatingPath (Runtime class dictionary)
- gui.game_loading.settings.GameLoadingSettings - **DECLARES_METHOD** -> gui.game_loading.settings.GameLoadingSettings.getLoginStateViewSettings (Runtime class dictionary)
- gui.game_loading.settings - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.settings.MilestonesTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.settings.MilestonesTypes - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.settings.MilestonesTypes - **DECLARES_METHOD** -> gui.game_loading.settings.MilestonesTypes._member_type_ (Runtime class dictionary)