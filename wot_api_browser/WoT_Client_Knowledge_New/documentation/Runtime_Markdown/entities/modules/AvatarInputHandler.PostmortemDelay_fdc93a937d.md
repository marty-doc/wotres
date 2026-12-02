# AvatarInputHandler.PostmortemDelay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.PostmortemDelay
- **Objects:** 99
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.PostmortemDelay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/PostmortemDelay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ArcadeCamera", 
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "Math", 
    "PostmortemDelay", 
    "absolute_import", 
    "g_playerEvents", 
    "math", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PostmortemDelay.ArcadeCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "REASONS_AFFECT_CAMERA_DIRECTLY", 
    "_ArcadeCamera__adjustMinDistForShotPointCalc", 
    "_ArcadeCamera__applyNoiseImpulse", 
    "_ArcadeCamera__calcAimMatrix", 
    "_ArcadeCamera__calcAimOffset", 
    "_ArcadeCamera__calcCurOscillatorAcceleration", 
    "_ArcadeCamera__calcFocalPoint", 
    "_ArcadeCamera__calcRelativeDist", 
    "_ArcadeCamera__calculateInputInertiaMinMax", 
    "_ArcadeCamera__changeZoomState", 
    "_ArcadeCamera__checkNewDistance", 
    "_ArcadeCamera__compareCurrStateSettingsKey", 
    "_ArcadeCamera__getAbsoluteDistRange", 
    "_ArcadeCamera__getVehicleMProv", 
    "_ArcadeCamera__hideCommanderCamHint", 
    "_ArcadeCamera__isSettingsEnabled", 
    "_ArcadeCamera__keepCameraOrientation", 
    "_ArcadeCamera__onRecreateDevice", 
    "_ArcadeCamera__setCamera", 
    "_ArcadeCamera__setCameraAimPoint", 
    "_ArcadeCamera__setCameraPosition", 
    "_ArcadeCamera__setVehicleMProv", 
    "_ArcadeCamera__settingsCache", 
    "_ArcadeCamera__setupCameraProviders", 
    "_ArcadeCamera__setupCameraTransition", 
    "_ArcadeCamera__startInputInertiaTransition", 
    "_ArcadeCamera__update", 
    "_ArcadeCamera__updateAdvancedCollision", 
    "_ArcadeCamera__updateAngles", 
    "_ArcadeCamera__updateCollideAnimator", 
    "_ArcadeCamera__updateLodBiasForTanks", 
    "_ArcadeCamera__updateOscillators", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_FOCAL_POINT_CHANGE_SPEED", 
    "_FOCAL_POINT_MIN_DIFF", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_aimOffset", 
    "_cameraUpdate", 
    "_createCamera", 
    "_getConfigsKey", 
    "_getFovRatio", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_setDynamicCollisions", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "angles", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "cloneState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "focusOnPos", 
    "getCameraDistance", 
    "getPivotSettings", 
    "getReasonsAffectCameraDirectly", 
    "getTargetMProv", 
    "handleKeyEvent", 
    "inputInertiaTeleport", 
    "isCamInTransition", 
    "isCameraDynamic", 
    "isInArcadeZoomState", 
    "reinitMatrix", 
    "reload", 
    "restartCameraTransition", 
    "setCameraDistance", 
    "setPivotSettings", 
    "setToVehicleDirection", 
    "setUserConfigValue", 
    "setYawPitch", 
    "shiftCamPos", 
    "update", 
    "vehicleMProv", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oscillationsZoomMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__changeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__checkNewDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Crew and Skills, Equipment and Consumables

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Camera and View, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Animation, Camera and View, Equipment and Consumables

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._getFovRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Camera and View, Equipment and Consumables

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.angles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.cloneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferredPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getTargetMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Camera and View

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.inputInertiaTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCamInTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.isInArcadeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.reinitMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.restartCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setToVehicleDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setYawPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.shiftCamPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.PostmortemDelay.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.PostmortemDelay.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Logging and Diagnostics

### AvatarInputHandler.PostmortemDelay.PostmortemDelay

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "FADE_DELAY_TIME", 
    "KILLER_VEHICLE_CAMERA_DISTANCE", 
    "KILLER_VEHICLE_CAMERA_PIVOT_SETTINGS", 
    "KILLER_VEHICLE_PITCH_OFFSET", 
    "KILLER_VISION_TIME", 
    "_PostmortemDelay__cancelWait", 
    "_PostmortemDelay__fadeScreen", 
    "_PostmortemDelay__moveCameraTo", 
    "_PostmortemDelay__onContinueBattle", 
    "_PostmortemDelay__onKillerVisionFinished", 
    "_PostmortemDelay__onRoundFinished", 
    "_PostmortemDelay__onVehicleLeaveWorld", 
    "_PostmortemDelay__setCameraSettings", 
    "_PostmortemDelay__showChoiceWindow", 
    "_PostmortemDelay__startKillerVision", 
    "_PostmortemDelay__tryStartKillerVision", 
    "destroy", 
    "handleMouseEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__cancelWait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__fadeScreen

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__moveCameraTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onContinueBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onKillerVisionFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onRoundFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__setCameraSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__showChoiceWindow

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__startKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__tryStartKillerVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Events and Handlers, Controls and Input, Equipment and Consumables, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input, Timers and Scheduling

### AvatarInputHandler.PostmortemDelay.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Controls and Input, Timers and Scheduling

## Relationships

- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__showChoiceWindow (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay.stop (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__cancelWait (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay.destroy (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onContinueBattle (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__startKillerVision (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onRoundFinished (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay.start (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__tryStartKillerVision (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.PostmortemDelay - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.PostmortemDelay.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.PostmortemDelay - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.PostmortemDelay - **IMPORTS** -> math (Runtime module namespace reference)