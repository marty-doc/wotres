# gui.game_loading.state_machine.states.slide

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.slide
- **Objects:** 40
- **Updated:** 2026-12-02 11:05:46

## Objects

### gui.game_loading.state_machine.states.slide

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/slide.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseState", 
    "BaseViewResourcesTickingState", 
    "ImageViewSettingsModel", 
    "InfoStyles", 
    "ResMgr", 
    "SlideState", 
    "StateFlags", 
    "StaticSlideState", 
    "TickingMode", 
    "_isImageFileExists", 
    "_logger", 
    "_showImage", 
    "game_loading_bindings", 
    "loggers", 
    "normalizeGfImagePath", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "_releaseWaiting", 
    "_resetWaiting", 
    "_waiting", 
    "clear", 
    "initWaiting", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState._releaseWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState._resetWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState.initWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseState.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._beforeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._onMinDurationTimeReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._selectResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.ImageViewSettingsModel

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

### gui.game_loading.state_machine.states.slide.InfoStyles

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

**Additional Topics:** Vehicle Customization, User Interface

### gui.game_loading.state_machine.states.slide.InfoStyles._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.InfoStyles"
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.game_loading.state_machine.states.slide.SlideState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_beforeView", 
    "_firstImageToShow", 
    "_firstShownImage", 
    "_imageViewSettings", 
    "_lastShownImage", 
    "_onMinDurationTimeReached", 
    "_selectResource", 
    "_startFromFirstShownImage", 
    "_stop", 
    "_view", 
    "lastShownImage", 
    "setImage"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.SlideState._beforeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.SlideState._onMinDurationTimeReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.SlideState._selectResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.state_machine.states.slide.SlideState._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.SlideState._view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.SlideState.lastShownImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.SlideState.setImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.SlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StaticSlideState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_image", 
    "_imageViewSettings", 
    "_images", 
    "_onEntered", 
    "_onExited", 
    "lastShownImage", 
    "setImage", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StaticSlideState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StaticSlideState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StaticSlideState.lastShownImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StaticSlideState.setImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.StaticSlideState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.slide.StaticSlideState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.TickingMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.slide.TickingMode._member_type_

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
  "owner_class": "gui.game_loading.state_machine.states.slide.TickingMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Timers and Scheduling

### gui.game_loading.state_machine.states.slide._isImageFileExists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (image)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.game_loading.state_machine.states.slide._showImage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (image, settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.slide.normalizeGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, User Interface

## Relationships

- gui.game_loading.state_machine.states.slide - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide.BaseState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState.initWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState._releaseWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState._resetWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.StaticSlideState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.StaticSlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.slide.StaticSlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.slide.StaticSlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.slide.StaticSlideState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.slide.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.StaticSlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.StaticSlideState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.StaticSlideState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide.ImageViewSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.InfoStyles - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.InfoStyles - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.InfoStyles - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.InfoStyles._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.slide - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide.SlideState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.slide.SlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.SlideState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.SlideState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.SlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.SlideState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.SlideState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide.SlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.SlideState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.slide - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.slide.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.TickingMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.slide.TickingMode - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.slide.TickingMode._member_type_ (Runtime class dictionary)