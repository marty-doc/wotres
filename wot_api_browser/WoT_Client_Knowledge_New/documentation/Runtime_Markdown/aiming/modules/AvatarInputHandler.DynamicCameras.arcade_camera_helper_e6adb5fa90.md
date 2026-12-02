# AvatarInputHandler.DynamicCameras.arcade_camera_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.arcade_camera_helper
- **Objects:** 86
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.DynamicCameras.arcade_camera_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CollideAnimatorEasing", 
    "EASING_FUNCTION_MAP", 
    "EScrollDir", 
    "EXPONENTIAL_EASING", 
    "Enum", 
    "ISettingsCore", 
    "LINEAR_EASING", 
    "MinMax", 
    "OverScrollProtector", 
    "SQUARE_EASING", 
    "ZoomState", 
    "ZoomStateSwitcher", 
    "absolute_import", 
    "dependency", 
    "division", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "readAngle", 
    "readEasing", 
    "readFloat", 
    "readInt", 
    "readString", 
    "readVec2", 
    "readZoomState", 
    "time"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, interval)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing"
}

**Additional Topics:** Animation, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing"
}

**Additional Topics:** Animation, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing"
}

**Additional Topics:** Animation, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IN", 
    "OUT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "convertDZ"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir.convertDZ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EXPONENTIAL_EASING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start, end, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.LINEAR_EASING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MinMax(min, max)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "min"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MinMax object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MinMax object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.max

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.min

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_OverScrollProtector__eScrollDirection", 
    "_OverScrollProtector__interval", 
    "_OverScrollProtector__lastScrollTime", 
    "isProtecting", 
    "reset", 
    "start", 
    "updateOnScroll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.isProtecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interval, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.updateOnScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.SQUARE_EASING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ZoomState(distRange, scrollSensitivity, sensitivity, angleRangeOnMinDist, angleRangeOnMaxDist, transitionDurationIn, transitionDurationOut, transitionEasingIn, transitionEasingOut, focusRadiusOnMinMaxDist, heightAboveBaseOnMinMaxDist, overScrollProtectOnMax, overScrollProtectOnMin, minLODBiasForTanks, settingsKey)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "angleRangeOnMaxDist", 
    "angleRangeOnMinDist", 
    "distRange", 
    "focusRadiusOnMinMaxDist", 
    "heightAboveBaseOnMinMaxDist", 
    "minLODBiasForTanks", 
    "overScrollProtectOnMax", 
    "overScrollProtectOnMin", 
    "scrollSensitivity", 
    "sensitivity", 
    "settingsKey", 
    "transitionDurationIn", 
    "transitionDurationOut", 
    "transitionEasingIn", 
    "transitionEasingOut"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ZoomState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ZoomState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMaxDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMinDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.distRange

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.focusRadiusOnMinMaxDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.heightAboveBaseOnMinMaxDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.minLODBiasForTanks

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMax

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.scrollSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.sensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.settingsKey

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationIn

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationOut

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingIn

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingOut

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NONE_INDEX", 
    "_ZoomStateSwitcher__currentZoomState", 
    "_ZoomStateSwitcher__getState", 
    "_ZoomStateSwitcher__index", 
    "_ZoomStateSwitcher__isEnabledBySettings", 
    "_ZoomStateSwitcher__isIndexValid", 
    "_ZoomStateSwitcher__settings", 
    "_ZoomStateSwitcher__zoomStates", 
    "getCurrentState", 
    "getNextState", 
    "getPrevState", 
    "isEmpty", 
    "loadConfig", 
    "reset", 
    "setCurrentState", 
    "switchToState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, startIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getPrevState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.loadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.setCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.switchToState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readAngle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readEasing

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readVec2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readZoomState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.min (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.max (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.isProtecting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.updateOnScroll (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper - **IMPORTS** -> time (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir.convertDZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getNextState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.setCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__getState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getPrevState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.isEmpty (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.loadConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.switchToState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingOut (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.minLODBiasForTanks (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationOut (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.heightAboveBaseOnMinMaxDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.sensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.settingsKey (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.distRange (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMax (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMaxDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMin (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMinDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingIn (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationIn (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.focusRadiusOnMinMaxDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.scrollSensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper - **IMPORTS** -> math (Runtime module namespace reference)