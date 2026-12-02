# SectorBase

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/SectorBase
- **Objects:** 162
- **Updated:** 2026-12-02 10:57:04

## Objects

### SectorBase

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/SectorBase.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "FlagModel", 
    "FlagSettings", 
    "GRAPHICS", 
    "ISettingsCore", 
    "Matrix", 
    "ResMgr", 
    "SectorBase", 
    "SoundGroups", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "_SectorBaseSettingsCache", 
    "_g_sectorBaseSettings", 
    "absolute_import", 
    "dependency", 
    "division"
  ]
}

### SectorBase.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects, Maps and Environment, Resources and Configuration

### SectorBase.FlagModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "changeFlagColor", 
    "model", 
    "setupFlag", 
    "startFlagAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### SectorBase.FlagModel.changeFlagColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.FlagModel"
}

**Additional Topics:** Battle Modes and Scenarios

### SectorBase.FlagModel.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagModel"
}

**Additional Topics:** Battle Modes and Scenarios

### SectorBase.FlagModel.setupFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, flagSettings, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.FlagModel"
}

**Additional Topics:** Battle Modes and Scenarios

### SectorBase.FlagModel.startFlagAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.FlagModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios

### SectorBase.FlagSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FlagSettings(flagCompounModel, flagAlias, flagAnim, flagBackgroundTex, flagEmblemTex, flagEmblemTexCoords, spaceID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flagAlias", 
    "flagAnim", 
    "flagBackgroundTex", 
    "flagCompounModel", 
    "flagEmblemTex", 
    "flagEmblemTexCoords", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FlagSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FlagSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.flagAlias

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.flagAnim

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.flagBackgroundTex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.flagCompounModel

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.flagEmblemTex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.flagEmblemTexCoords

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.FlagSettings.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

**Additional Topics:** BigWorld Engine, Resources and Configuration, XML and Game Configuration

### SectorBase.GRAPHICS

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

**Additional Topics:** Graphics and Rendering

### SectorBase.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.GRAPHICS"
}

**Additional Topics:** Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### SectorBase.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.GRAPHICS"
}

**Additional Topics:** Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### SectorBase.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.GRAPHICS"
}

**Additional Topics:** User Interface, Graphics and Rendering

### SectorBase.ISettingsCore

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.ISettingsCore"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### SectorBase.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

**Additional Topics:** Entities and Components, User Interface

### SectorBase.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

**Additional Topics:** Localization and Text

### SectorBase.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

**Additional Topics:** User Interface

### SectorBase.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### SectorBase.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

**Additional Topics:** Localization and Text

### SectorBase.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Matrix"
}

**Additional Topics:** Localization and Text

### SectorBase.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.SectorBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_OVER_TERRAIN_HEIGHT", 
    "_PLAYER_TEAM_PARAMS", 
    "_SectorBase__getTeamParams", 
    "_SectorBase__settingsCore", 
    "active", 
    "isPlayerTeam", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "set_capturingStopped", 
    "set_expectedCaptureTime", 
    "set_invadersCount", 
    "set_isActive", 
    "set_isCaptured", 
    "set_pointsPercentage"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### SectorBase.SectorBase._SectorBase__getTeamParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.active

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.isPlayerTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.set_capturingStopped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.set_expectedCaptureTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.set_invadersCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.set_isCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.SectorBase.set_pointsPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.SectorBase"
}

### SectorBase.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SectorBase.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

**Additional Topics:** Store and Purchases

### SectorBase.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

**Additional Topics:** Controls and Input

### SectorBase.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

**Additional Topics:** Controls and Input

### SectorBase.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

**Additional Topics:** Store and Purchases

### SectorBase.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SectorBase.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

**Additional Topics:** Store and Purchases

### SectorBase.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

**Additional Topics:** Controls and Input

### SectorBase.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

**Additional Topics:** Controls and Input

### SectorBase.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

**Additional Topics:** Store and Purchases

### SectorBase.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SectorBase.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

**Additional Topics:** Store and Purchases

### SectorBase.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

**Additional Topics:** Controls and Input

### SectorBase.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

**Additional Topics:** Controls and Input

### SectorBase.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

**Additional Topics:** Store and Purchases

### SectorBase.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase._SectorBaseSettingsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "initSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase._SectorBaseSettingsCache.initSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "SectorBase._SectorBaseSettingsCache"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### SectorBase._g_sectorBaseSettings

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

## Relationships

- SectorBase._SectorBaseSettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SectorBase._SectorBaseSettingsCache - **DECLARES_METHOD** -> SectorBase._SectorBaseSettingsCache.initSettings (Runtime class dictionary)
- SectorBase.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.clearStorages (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_PROPERTY** -> SectorBase.ISettingsCore.isReady (Runtime property descriptor)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.revertSettings (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.applySetting (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.fini (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.applyStorages (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_PROPERTY** -> SectorBase.ISettingsCore.interfaceScale (Runtime property descriptor)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.packSettings (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.isSettingChanged (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.clear (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_PROPERTY** -> SectorBase.ISettingsCore.serverSettings (Runtime property descriptor)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.init (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.previewSetting (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.getSetting (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.getApplyMethod (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_PROPERTY** -> SectorBase.ISettingsCore.storages (Runtime property descriptor)
- SectorBase.ISettingsCore - **DECLARES_PROPERTY** -> SectorBase.ISettingsCore.options (Runtime property descriptor)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.applySettings (Runtime class dictionary)
- SectorBase.ISettingsCore - **DECLARES_METHOD** -> SectorBase.ISettingsCore.confirmChanges (Runtime class dictionary)
- SectorBase.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.preMultiply (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.perspectiveProjection (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.set (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.get (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.applyVector (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setElement (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setScale (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.applyToAxis (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.postMultiply (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.lookAt (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.invertOrthonormal (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.pitch (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.translation (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.yaw (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setRotateY (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setRotateX (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setTranslate (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setRotateZ (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.applyToOrigin (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.orthogonalProjection (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.scale (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.applyV4Point (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.getElement (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setRotateYPR (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.roll (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.invert (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.determinant (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setZero (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.applyPoint (Runtime class dictionary)
- SectorBase.Matrix - **DECLARES_PROPERTY** -> SectorBase.Matrix.isMirrored (Runtime property descriptor)
- SectorBase.Matrix - **DECLARES_METHOD** -> SectorBase.Matrix.setIdentity (Runtime class dictionary)
- SectorBase.FlagSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- SectorBase.FlagSettings - **DECLARES_METHOD** -> SectorBase.FlagSettings._make (Runtime class dictionary)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.flagEmblemTex (Runtime property descriptor)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.spaceID (Runtime property descriptor)
- SectorBase.FlagSettings - **DECLARES_METHOD** -> SectorBase.FlagSettings._replace (Runtime class dictionary)
- SectorBase.FlagSettings - **DECLARES_METHOD** -> SectorBase.FlagSettings._asdict (Runtime class dictionary)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.flagAlias (Runtime property descriptor)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.flagCompounModel (Runtime property descriptor)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.flagAnim (Runtime property descriptor)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.flagEmblemTexCoords (Runtime property descriptor)
- SectorBase.FlagSettings - **DECLARES_PROPERTY** -> SectorBase.FlagSettings.flagBackgroundTex (Runtime property descriptor)
- SectorBase.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.set (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.flatDistTo (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.y (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.tuple (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.length (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.normalise (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.lengthSquared (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.distSqrTo (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.distTo (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.x (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.isReference (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.cross2D (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.getVector (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.scale (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.z (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.setVector (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.list (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_PROPERTY** -> SectorBase.Vector4.w (Runtime property descriptor)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.setPitchYaw (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.flatDistSqrTo (Runtime class dictionary)
- SectorBase.Vector4 - **DECLARES_METHOD** -> SectorBase.Vector4.dot (Runtime class dictionary)
- SectorBase.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.set (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.flatDistTo (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.distTo (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.pitch (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.distSqrTo (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.cross2D (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.scale (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.angle (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.setVector (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.yaw (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.getVector (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.isZero (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.lengthSquared (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.tuple (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.normalise (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.setPitchYaw (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.isReference (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.z (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.list (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.signedAngle (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.flatDistSqrTo (Runtime class dictionary)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.length (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.y (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_PROPERTY** -> SectorBase.Vector3.x (Runtime property descriptor)
- SectorBase.Vector3 - **DECLARES_METHOD** -> SectorBase.Vector3.dot (Runtime class dictionary)
- SectorBase.FlagModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- SectorBase.FlagModel - **DECLARES_METHOD** -> SectorBase.FlagModel.changeFlagColor (Runtime class dictionary)
- SectorBase.FlagModel - **DECLARES_METHOD** -> SectorBase.FlagModel.startFlagAnimation (Runtime class dictionary)
- SectorBase.FlagModel - **DECLARES_PROPERTY** -> SectorBase.FlagModel.model (Runtime property descriptor)
- SectorBase.FlagModel - **DECLARES_METHOD** -> SectorBase.FlagModel.setupFlag (Runtime class dictionary)
- SectorBase - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- SectorBase - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- SectorBase - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- SectorBase - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- SectorBase.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- SectorBase.GRAPHICS - **DECLARES_METHOD** -> SectorBase.GRAPHICS.getColorSettings (Runtime class dictionary)
- SectorBase.GRAPHICS - **DECLARES_METHOD** -> SectorBase.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- SectorBase.GRAPHICS - **DECLARES_METHOD** -> SectorBase.GRAPHICS.getScreenConstants (Runtime class dictionary)
- SectorBase.SectorBase - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.set_invadersCount (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.set_isActive (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.set_expectedCaptureTime (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.active (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase._SectorBase__getTeamParams (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.prerequisites (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.onEnterWorld (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.isPlayerTeam (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.set_isCaptured (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.onLeaveWorld (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.set_pointsPercentage (Runtime class dictionary)
- SectorBase.SectorBase - **DECLARES_METHOD** -> SectorBase.SectorBase.set_capturingStopped (Runtime class dictionary)
- SectorBase.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.set (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.flatDistTo (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_PROPERTY** -> SectorBase.Vector2.y (Runtime property descriptor)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.tuple (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_PROPERTY** -> SectorBase.Vector2.length (Runtime property descriptor)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.normalise (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_PROPERTY** -> SectorBase.Vector2.lengthSquared (Runtime property descriptor)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.distSqrTo (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.distTo (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_PROPERTY** -> SectorBase.Vector2.x (Runtime property descriptor)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.angle (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_PROPERTY** -> SectorBase.Vector2.isReference (Runtime property descriptor)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.cross2D (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.getVector (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.scale (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.setVector (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.list (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.setPitchYaw (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.signedAngle (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.flatDistSqrTo (Runtime class dictionary)
- SectorBase.Vector2 - **DECLARES_METHOD** -> SectorBase.Vector2.dot (Runtime class dictionary)
- SectorBase - **IMPORTS** -> BigWorld (Runtime module namespace reference)