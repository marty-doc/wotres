# AvatarInputHandler.DynamicCameras.kill_cam_camera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.kill_cam_camera
- **Objects:** 293
- **Updated:** 2026-12-02 10:56:39

## Objects

### AvatarInputHandler.DynamicCameras.kill_cam_camera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "Callable", 
    "CallbackPauseManager", 
    "DeathCamEvent", 
    "Enum", 
    "IBattleSessionProvider", 
    "IS_DEVELOPMENT", 
    "KillCamera", 
    "LOOK_AT_KILLER_DURATION", 
    "Math", 
    "MatrixAnimation", 
    "MinMax", 
    "PausedMomentInfo", 
    "StartCamDirection", 
    "Vector2", 
    "Vector3", 
    "_FINAL_SPIN_DEGREE", 
    "_FINISH_MOVE_DEGREE", 
    "_HIDE_BUSHES_DURING_TRAJECTORY", 
    "_KILLER_MARKER_DELAY", 
    "_LOOK_AT_KILLER_PITCH_OFFSET", 
    "_LOOK_AT_KILLER_TRANSITION", 
    "_LOOK_AT_KILLER_YAW_OFFSET", 
    "_MARKER_FADEOUT_DELAY", 
    "_MAX_DISTANCE_TO_PLAYER", 
    "_MAX_TIME_TO_PLAYER", 
    "_MIN_DISTANCE_TO_PLAYER", 
    "_MIN_TIME_TO_PLAYER", 
    "_PHASE_TRANSITION_DELAY", 
    "_QUICK_SPIN_DURATION", 
    "_RESUME_TIME_SPEED", 
    "_SPOTTED_TRAJECTORY_DELAY", 
    "_TRAJECTORY_TIME_FOLLOW_SETBACK", 
    "_UNSPOTTED_MARKER_DELAY", 
    "_WATER_COLLISION_MAX_DISTANCE", 
    "_boolFromString", 
    "_floatFromString", 
    "_logger", 
    "_registerLocalConstantWatcher", 
    "absolute_import", 
    "convertDegreeToRad", 
    "dependency", 
    "division", 
    "getCameraAsSettingsHolder", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera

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

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oscillationsZoomMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__changeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__checkNewDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Crew and Skills, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Animation, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getFovRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.angles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.cloneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferredPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getTargetMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Entities and Components

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.inputInertiaTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCamInTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isInArcadeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reinitMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.restartCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setToVehicleDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setYawPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.shiftCamPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.pauseCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.resumeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider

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

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "_KillCamera__adjustCameraDistance", 
    "_KillCamera__collisionLoop", 
    "_KillCamera__enableTreeHiding", 
    "_KillCamera__getCameraLength", 
    "_KillCamera__getPointAboveWater", 
    "_KillCamera__getPointBeforeCollision", 
    "_KillCamera__guiSessionProvider", 
    "_KillCamera__moveCameraTo", 
    "_KillCamera__onKillerVisionFinished", 
    "_KillCamera__pauseMove", 
    "_KillCamera__prepareMatrixWithTrajectoryPoints", 
    "_KillCamera__resumeMove", 
    "_KillCamera__setCameraSettings", 
    "_KillCamera__setCurrentState", 
    "_KillCamera__setCursorCollision", 
    "_KillCamera__setKillCamDistance", 
    "_KillCamera__setupCameraYawPitchBeforeSpin", 
    "_KillCamera__shouldHideBushes", 
    "_KillCamera__startPhaseOneSpotted", 
    "_KillCamera__startPhaseOneUnspotted", 
    "_KillCamera__startPhaseThreeSpotted", 
    "_KillCamera__startPhaseThreeUnspotted", 
    "_KillCamera__startPhaseTwoSpotted", 
    "_KillCamera__startPhaseTwoUnspotted", 
    "_KillCamera__startTransitionPhase", 
    "_KillCamera__transitionToSpottedFinish", 
    "_KillCamera__transitionToSpottedPhaseThree", 
    "_KillCamera__transitionToSpottedPhaseTwo", 
    "_KillCamera__transitionToUnspottedFinish", 
    "_KillCamera__transitionToUnspottedPhaseThree", 
    "_KillCamera__transitionToUnspottedPhaseTwo", 
    "_KillCamera__updateCameraSettingsOnPause", 
    "_createCamera", 
    "_getConfigsKey", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "calculatePhaseDurations", 
    "calculateProperTravelTime", 
    "currentState", 
    "delayMgr", 
    "disable", 
    "enable", 
    "hasNonPiercedDamage", 
    "hasProjectilePierced", 
    "isCameraRotationInverted", 
    "isNonPenetratingExplosion", 
    "isSPG", 
    "playerHuskID", 
    "projectileTriNorm", 
    "resetCamera", 
    "setCameraToLookTowards", 
    "setCollisionsOnlyAtPos", 
    "setTestData", 
    "startKillerVision", 
    "startPlayerVision", 
    "stopActiveVision", 
    "trajectoryPoints", 
    "update", 
    "userInterruption"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__adjustCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__collisionLoop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__enableTreeHiding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHidden)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getCameraLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointAboveWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, cameraLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointBeforeCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, cameraLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__moveCameraTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__onKillerVisionFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__pauseMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__resumeMove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCameraSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCursorCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setKillCamDistance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spinVector, isInverted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__shouldHideBushes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneUnspotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeUnspotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoUnspotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startTransitionPhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseThree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseTwo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseThree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseTwo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__updateCameraSettingsOnPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculatePhaseDurations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculateProperTravelTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.currentState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.delayMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasNonPiercedDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasProjectilePierced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isCameraRotationInverted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isNonPenetratingExplosion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.playerHuskID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.projectileTriNorm

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.resetCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCameraToLookTowards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCollisionsOnlyAtPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setTestData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startKillerVision

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startPlayerVision

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.stopActiveVision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.trajectoryPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.userInterruption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.LOOK_AT_KILLER_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "keyframes", 
    "loop", 
    "time"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.keyframes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.loop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MinMax object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MinMax object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.max

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.min

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PausedMomentInfo(cameraMatrix, keyframes, elapsedTime, keyFramesTime, yaw, pitch, distance, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cameraMatrix", 
    "distance", 
    "elapsedTime", 
    "focusRadius", 
    "heightAboveBase", 
    "keyFramesTime", 
    "keyframes", 
    "pitch", 
    "yaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PausedMomentInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PausedMomentInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.cameraMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.distance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.elapsedTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.focusRadius

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.heightAboveBase

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyFramesTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyframes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AWAY_FROM_TARGET", 
    "TOWARDS_TARGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._FINAL_SPIN_DEGREE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

55

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._FINISH_MOVE_DEGREE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._HIDE_BUSHES_DURING_TRAJECTORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera._KILLER_MARKER_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.DynamicCameras.kill_cam_camera._LOOK_AT_KILLER_PITCH_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._LOOK_AT_KILLER_TRANSITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._LOOK_AT_KILLER_YAW_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MARKER_FADEOUT_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MAX_DISTANCE_TO_PLAYER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MAX_TIME_TO_PLAYER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MIN_DISTANCE_TO_PLAYER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._MIN_TIME_TO_PLAYER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._PHASE_TRANSITION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._QUICK_SPIN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._RESUME_TIME_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._SPOTTED_TRAJECTORY_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells, Detection and Visibility, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.kill_cam_camera._TRAJECTORY_TIME_FOLLOW_SETBACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera._UNSPOTTED_MARKER_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.kill_cam_camera._WATER_COLLISION_MAX_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._boolFromString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._floatFromString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera._registerLocalConstantWatcher

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (constants, name, convert)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.convertDegreeToRad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (angleDegree)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.kill_cam_camera.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.keyframes (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.time (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MatrixAnimation.loop (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent.EventType (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.DeathCamEvent.State (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.StartCamDirection._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.min (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax.max (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.MinMax._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.focusRadius (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyframes (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.distance (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.cameraMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.elapsedTime (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.keyFramesTime (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.heightAboveBase (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.PausedMomentInfo.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasNonPiercedDamage (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoUnspotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getCameraLength (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__shouldHideBushes (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCameraToLookTowards (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.projectileTriNorm (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setKillCamDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCursorCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.playerHuskID (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__pauseMove (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneUnspotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startKillerVision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.hasProjectilePierced (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeUnspotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointAboveWater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedFinish (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseTwoSpotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.trajectoryPoints (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.delayMgr (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isCameraRotationInverted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isSPG (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseOneSpotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__getPointBeforeCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculateProperTravelTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.currentState (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.userInterruption (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__enableTreeHiding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToSpottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.stopActiveVision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__collisionLoop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__resumeMove (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.isNonPenetratingExplosion (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.calculatePhaseDurations (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startPhaseThreeSpotted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__startTransitionPhase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__adjustCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__transitionToUnspottedFinish (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setCollisionsOnlyAtPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.resetCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera._KillCamera__updateCameraSettingsOnPause (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.startPlayerVision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.KillCamera.setTestData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.CallbackPauseManager.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.kill_cam_camera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.kill_cam_camera.Callable._gorg (Runtime class dictionary)