# grinch.gui.game_control.performance_analyzer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/grinch.gui.game_control.performance_analyzer
- **Objects:** 36
- **Updated:** 2026-12-02 11:00:25

## Objects

### grinch.gui.game_control.performance_analyzer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/game_control/performance_analyzer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_PERFORMANCE_GROUP_LIMITS", 
    "GRAPHICS", 
    "IPerformanceAnalyzer", 
    "ISettingsCore", 
    "LimitType", 
    "PerformanceAnalyzer", 
    "PerformanceGroup", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### grinch.gui.game_control.performance_analyzer.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### grinch.gui.game_control.performance_analyzer.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering, Resources and Configuration

### grinch.gui.game_control.performance_analyzer.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.GRAPHICS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Graphics and Rendering

### grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### grinch.gui.game_control.performance_analyzer.LimitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer.LimitType._member_type_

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
  "owner_class": "grinch.gui.game_control.performance_analyzer.LimitType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PerformanceAnalyzer__analyzeClientSystem", 
    "_PerformanceAnalyzer__settingsCore", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "grinch.skeletons.performance_analyzer.IPerformanceAnalyzer"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupLimitMap, defaultGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer.PerformanceGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK", 
    "VERY_HIGH_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### grinch.gui.game_control.performance_analyzer._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

## Relationships

- grinch.gui.game_control.performance_analyzer - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.GRAPHICS - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.GRAPHICS.getColorSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.GRAPHICS - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.GRAPHICS - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.GRAPHICS.getScreenConstants (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.LimitType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.LimitType - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.LimitType._member_type_ (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.game_control.performance_analyzer.PerformanceGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.clearStorages (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.isReady (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.revertSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.applySetting (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.fini (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.applyStorages (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.interfaceScale (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.packSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.isSettingChanged (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.clear (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.serverSettings (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.init (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.previewSetting (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.getSetting (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.getApplyMethod (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.storages (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_PROPERTY** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.options (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.applySettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.ISettingsCore.confirmChanges (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer - **INHERITS** -> grinch.skeletons.performance_analyzer.IPerformanceAnalyzer (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer - **DECLARES_METHOD** -> grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer - **IMPORTS** -> BigWorld (Runtime module namespace reference)