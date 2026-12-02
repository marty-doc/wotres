# AvatarInputHandler.RespawnDeathMode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/AvatarInputHandler.RespawnDeathMode
- **Objects:** 158
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.RespawnDeathMode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/RespawnDeathMode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "GUI", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "RespawnDeathMode", 
    "SoundGroups", 
    "absolute_import", 
    "aih_global_binding", 
    "clamp", 
    "dependency", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera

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

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oscillationsZoomMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__changeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__checkNewDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Crew and Skills, Entities and Components

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Camera and View, Entities and Components

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Animation, Camera and View, Entities and Components

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getFovRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Camera and View, Entities and Components

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.angles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.cloneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Damage and Destruction, Entities and Components

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferredPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getTargetMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Camera and View

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.inputInertiaTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCamInTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isInArcadeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reinitMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.restartCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setToVehicleDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setYawPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.shiftCamPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.IControlMode.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.RespawnDeathMode.IControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.RespawnDeathMode.IControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.resetGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.RespawnDeathMode.IControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RespawnDeathMode__aimOffset", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "guiSessionProvider", 
    "handleMouseEvent", 
    "isEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.aimingMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.RespawnDeathMode.clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.camera (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.RespawnDeathMode.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode - **IMPORTS** -> BigWorld (Runtime module namespace reference)