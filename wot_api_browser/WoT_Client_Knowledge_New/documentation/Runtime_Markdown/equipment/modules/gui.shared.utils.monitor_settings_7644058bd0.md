# gui.shared.utils.monitor_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.monitor_settings
- **Objects:** 57
- **Updated:** 2026-12-02 11:17:25

## Objects

### gui.shared.utils.monitor_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/monitor_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "BorderlessSize", 
    "GUI", 
    "MonitorSettings", 
    "VideoMode", 
    "WindowSize", 
    "absolute_import", 
    "findFirst", 
    "g_monitorSettings", 
    "getSuitableVideoModes", 
    "getSuitableWindowSizes", 
    "lmap", 
    "math"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BorderlessSize(behaviour, posX, posY, width, height, monitor)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "behaviour", 
    "height", 
    "monitor", 
    "posX", 
    "posY", 
    "width"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BorderlessSize object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BorderlessSize object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize.behaviour

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize.height

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize.monitor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize.posX

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize.posY

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.BorderlessSize.width

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.BorderlessSize"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "activeMonitor", 
    "borderlessSizes", 
    "changeBorderlessSize", 
    "changeMonitor", 
    "changeWindowSize", 
    "currentBorderlessSize", 
    "currentMonitor", 
    "currentVideoMode", 
    "currentWindowSize", 
    "isBorderless", 
    "isFullscreen", 
    "isMonitorChanged", 
    "isWindowed", 
    "maxParams", 
    "noRestartExclusiveFullscreenMonitorIndex", 
    "screenResolution", 
    "setBorderless", 
    "setGlyphCache", 
    "setWindowed", 
    "videoModes", 
    "videoModesForAdapterOutputIndex", 
    "windowMode", 
    "windowSizes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.activeMonitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.borderlessSizes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.changeBorderlessSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.changeMonitor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, monitorIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.changeWindowSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.currentBorderlessSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.currentMonitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.currentVideoMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.currentWindowSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.isBorderless

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.isFullscreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.isMonitorChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.isWindowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.maxParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.noRestartExclusiveFullscreenMonitorIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.screenResolution

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.setBorderless

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.setGlyphCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.setWindowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.videoModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.videoModesForAdapterOutputIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, adapterOutputIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.windowMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.MonitorSettings.windowSizes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VideoMode(index, width, height, colorDepth, label, refreshRate)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "colorDepth", 
    "height", 
    "index", 
    "label", 
    "refreshRate", 
    "width"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VideoMode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VideoMode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode.colorDepth

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode.height

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode.index

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode.refreshRate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.VideoMode.width

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.VideoMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WindowSize(width, height, refreshRate)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "height", 
    "refreshRate", 
    "width"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WindowSize object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WindowSize object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize.height

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize.refreshRate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.WindowSize.width

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.monitor_settings.WindowSize"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.g_monitorSettings

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_MonitorSettings__monitorChanged", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_MonitorSettings__suitableVideoModes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__suitableWindowSizes", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_MonitorSettings__currentMonitorIdx", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.shared.utils.monitor_settings.MonitorSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.getSuitableVideoModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.getSuitableWindowSizes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.shared.utils.monitor_settings.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Maps and Environment, Resources and Configuration

## Relationships

- gui.shared.utils.monitor_settings - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.utils.monitor_settings.MonitorSettings (Instance found in module global namespace)
- gui.shared.utils.monitor_settings - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.shared.utils.monitor_settings.VideoMode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.VideoMode.refreshRate (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.VideoMode._make (Runtime class dictionary)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.VideoMode.height (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.VideoMode._replace (Runtime class dictionary)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.VideoMode._asdict (Runtime class dictionary)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.VideoMode.index (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.VideoMode.label (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.VideoMode.width (Runtime property descriptor)
- gui.shared.utils.monitor_settings.VideoMode - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.VideoMode.colorDepth (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.monitor_settings.WindowSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.WindowSize.refreshRate (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.WindowSize._replace (Runtime class dictionary)
- gui.shared.utils.monitor_settings.WindowSize - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.WindowSize._make (Runtime class dictionary)
- gui.shared.utils.monitor_settings.WindowSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.WindowSize.height (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.WindowSize.width (Runtime property descriptor)
- gui.shared.utils.monitor_settings.WindowSize - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.WindowSize._asdict (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.BorderlessSize._make (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.BorderlessSize.height (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.BorderlessSize.behaviour (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.BorderlessSize._replace (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.BorderlessSize._asdict (Runtime class dictionary)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.BorderlessSize.monitor (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.BorderlessSize.width (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.BorderlessSize.posX (Runtime property descriptor)
- gui.shared.utils.monitor_settings.BorderlessSize - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.BorderlessSize.posY (Runtime property descriptor)
- gui.shared.utils.monitor_settings - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.utils.monitor_settings.MonitorSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.currentBorderlessSize (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.activeMonitor (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.noRestartExclusiveFullscreenMonitorIndex (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.isMonitorChanged (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.windowSizes (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.maxParams (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.currentMonitor (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.changeWindowSize (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.setWindowed (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.videoModes (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.changeBorderlessSize (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.isBorderless (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.isWindowed (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.isFullscreen (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.setBorderless (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.borderlessSizes (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.videoModesForAdapterOutputIndex (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.changeMonitor (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_METHOD** -> gui.shared.utils.monitor_settings.MonitorSettings.setGlyphCache (Runtime class dictionary)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.screenResolution (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.windowMode (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.currentWindowSize (Runtime property descriptor)
- gui.shared.utils.monitor_settings.MonitorSettings - **DECLARES_PROPERTY** -> gui.shared.utils.monitor_settings.MonitorSettings.currentVideoMode (Runtime property descriptor)
- gui.shared.utils.monitor_settings - **IMPORTS** -> BigWorld (Runtime module namespace reference)