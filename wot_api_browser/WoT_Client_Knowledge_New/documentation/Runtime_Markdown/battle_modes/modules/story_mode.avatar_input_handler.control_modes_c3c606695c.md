# story_mode.avatar_input_handler.control_modes

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.avatar_input_handler.control_modes
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:51

## Objects

### story_mode.avatar_input_handler.control_modes

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AIMING_MODE", 
    "AracdeMinefieldControleMode", 
    "ArcadeCamera", 
    "ArcadeControlMode", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CommandMapping", 
    "GUI", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "IStoryModeController", 
    "Keys", 
    "LockTargetDisabler", 
    "MapCaseControlMode", 
    "Math", 
    "OnboardingArcadeControlMode", 
    "OnboardingSniperControlMode", 
    "RECON_ABILITY", 
    "SMEntityViewMode", 
    "SMStrategicCamera", 
    "SMStrategicMapCaseControlMode", 
    "STAGES", 
    "SniperControlMode", 
    "SoundGroups", 
    "StoryModeArcadeCamera", 
    "StoryModeArcadeControlMode", 
    "StoryModeArcadeControlModeStartCamera", 
    "StoryModeArcadeMinefieldControlMode", 
    "StoryModeSniperControlMode", 
    "StrategicCamera", 
    "VEHICLE_BUNKER_TURRET_TAG", 
    "Vehicle", 
    "absolute_import", 
    "aih_global_binding", 
    "dependency", 
    "division", 
    "math", 
    "math_utils", 
    "observers", 
    "settings_constants", 
    "targetIsBunker", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.ArcadeCamera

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

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oscillationsZoomMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__changeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__checkNewDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Crew and Skills, Entities and Components

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Camera and View, Entities and Components

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Animation, Camera and View, Entities and Components

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._getFovRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Camera and View, Entities and Components

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Client-Server Communication, Entities and Components

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.angles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.cloneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Damage and Destruction, Entities and Components

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferredPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.getTargetMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Camera and View

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.inputInertiaTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCamInTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.isInArcadeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.reinitMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.restartCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setToVehicleDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.setYawPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.shiftCamPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.ArcadeCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.ArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider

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

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IControlMode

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

### story_mode.avatar_input_handler.control_modes.IControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.IControlMode.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### story_mode.avatar_input_handler.control_modes.IControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.onSwitchViewpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.IControlMode.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.resetAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.resetGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.selectViewPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.IControlMode.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.setGunMarkerFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.IControlMode.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.IControlMode.updateTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.IControlMode"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getCameraDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getPreferedPositionOnQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.MapCaseControlMode._initCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.MapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_START_ANGLE", 
    "_START_DISTANCE", 
    "create"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
  ]
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode._isLockTargetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "ABSOLUTE_VERTICAL_FOV", 
    "_DYNAMIC_ENABLED", 
    "_SMOOTHING_PIVOT_DELTA_FACTOR", 
    "_StrategicCamera__aimOffset", 
    "_StrategicCamera__applyNoiseImpulse", 
    "_StrategicCamera__calcAimOffset", 
    "_StrategicCamera__calcSmoothingPivotDelta", 
    "_StrategicCamera__cameraUpdate", 
    "_StrategicCamera__enableSwitchers", 
    "_StrategicCamera__getActiveDistRangeForArena", 
    "_StrategicCamera__getCameraAcceleration", 
    "_StrategicCamera__getCameraScrollMultiplier", 
    "_StrategicCamera__getDistRange", 
    "_StrategicCamera__getPivotPosition", 
    "_StrategicCamera__getTransitionCamDist", 
    "_StrategicCamera__readDynamicDistRangeData", 
    "_StrategicCamera__updateCameraYaw", 
    "_StrategicCamera__updateOscillator", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "calcVisibleAreaRatio", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "getCamDistRange", 
    "getCamTransitionDist", 
    "getCurSense", 
    "getCurrentCamDist", 
    "getDistRatio", 
    "isCameraDynamic", 
    "moveToPosition", 
    "reload", 
    "setMaxDist", 
    "teleport", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__enableSwitchers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getActiveDistRangeForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraScrollMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getPivotPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pivotHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getTransitionCamDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__readDynamicDistRangeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateCameraYaw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateOscillator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StrategicCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StrategicCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StrategicCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.calcVisibleAreaRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.StrategicCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamTransitionDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurSense

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurrentCamDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.getDistRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.moveToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.setMaxDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.teleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.StrategicCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.StrategicCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Vehicle Customization, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Vehicles, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Sound and Audio, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Events and Handlers, Crew and Skills, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### story_mode.avatar_input_handler.control_modes.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode.avatar_input_handler.control_modes.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.avatar_input_handler.control_modes.Vehicle"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- story_mode.avatar_input_handler.control_modes.StrategicCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.getDistRatio (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._handleSettingsChange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._readBaseCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcAimOffset (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getPivotPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.writeUserPreferences (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateOscillator (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.applyImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.moveToPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurSense (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.teleport (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._updateSettingsFromServer (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.calcVisibleAreaRatio (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.reload (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamTransitionDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__cameraUpdate (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.enableDynamicCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.camera (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__applyNoiseImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__readDynamicDistRangeData (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.isCameraDynamic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._getConfigsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._readConfigs (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getDistRange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getActiveDistRangeForArena (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.setMaxDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.getCamDistRange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getTransitionCamDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.applyDistantImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.getCurrentCamDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._makeCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__updateCameraYaw (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraAcceleration (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__getCameraScrollMultiplier (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._readUserCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StrategicCamera._StrategicCamera__enableSwitchers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StrategicCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.StrategicCamera.aimingSystem (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicMapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.isManualBind (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.isSelfVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.setAimingMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.getAimingMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.selectPlayer (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.updateTrajectory (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.resetGunMarkers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.setGUIVisible (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.updateShootingStatus (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.selectViewPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.prerequisites (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.resetAimingMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.onMinimapClicked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.onRecreateDevice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.onAutorotationChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.setObservedVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IControlMode.updateGunMarker (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> GUI (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> story_mode.gui.app_loader.observers (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeCamera.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_remoteCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.show (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.stopGUIVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.hasSpeedometer (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromShot (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.resetProperties (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_dotEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getMasterVehID (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.speedInfo (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showSplashHitEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onExtraHitted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_health (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_enhancements (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.startGUIVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getSpeed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_engineMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getStunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isPlayerTeam (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.reload (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_publicInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_perks (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_vehPostProgression (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showRammingEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isMainMultiGun (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_damageStickers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.collideSegmentExt (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onVehiclePickup (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.label (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getDescr (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_setupsIndexes (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.twinGunIndexes (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_setups (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.addModel (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onStaticCollision (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getVseContextInstance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_stunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.respawnVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_burnoutLevel (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_disabledSwitches (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_isCrewActive (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.turnoffThrottle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetached (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getMatinfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getAimParams (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getExtraHitPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onEnterWorld (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.maxHealth (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_isStrafing (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.delModel (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getServerGunAngles (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.hasMovingFlags (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.isAlive (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.stopVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.removeCameraCollider (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.showShooting (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.startVisual (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.dualGunIndex (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onArenaDestroyed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onPushed (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.isOnFire (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_steeringAngles (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onHealthChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.updateStunInfo (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_siegeState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.addCameraCollider (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getGunBurstParams (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isScout (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.activeGunIndexes (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isWheeledTech (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.typeCompDescr (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_isHidden (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_wheelsState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.refreshNationalVoice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.events (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.updateLaserSight (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.removeEdge (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getBounds (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.battleModifiers (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.drawEdge (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.Vehicle.isEnteringWorld (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onLeaveWorld (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.onDestroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.Vehicle - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.Vehicle.getOptionalDevices (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.camera (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.angles (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.reload (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._getFovRatio (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._readUserCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.applyImpulse (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateProperties (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.focusOnPos (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._readConfigs (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.cloneState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.setYawPitch (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._makeCfg (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeCamera - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.ArcadeCamera.aimingSystem (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.MapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.MapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.MapCaseControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.MapCaseControlMode._initCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.OnboardingSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera - **INHERITS** -> AvatarInputHandler.control_modes.ArcadeControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera._setupCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> Math (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.StoryModeArcadeMinefieldControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.missions (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.settings (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.IStoryModeController - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.OnboardingArcadeControlMode.isWinMessageShown (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__setupBinoculars (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.setForcedGuiControlMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__isFullStabilizationRequired (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.setObservedVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.enableLensEffects (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.BinocularsModeDesc (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.recreateCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode._setupCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.onRecreateDevice (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.onAutorotationChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SniperControlMode.onSiegeStateChanged (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode._setupCamera (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.ArcadeControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.ArcadeControlMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> Keys (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> math_utils (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> math (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.handleMouseEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.isSelfVehicle (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.create (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.isEnabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode._showMessage (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.camera (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.destroy (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMEntityViewMode - **DECLARES_PROPERTY** -> story_mode.avatar_input_handler.control_modes.SMEntityViewMode.curVehicleID (Runtime property descriptor)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicCamera._getPlayerPosition (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicCamera.enable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicCamera.update (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicCamera._tick (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicCamera.disable (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.SMStrategicCamera - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.SMStrategicCamera._getConfigsKey (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.StoryModeSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.STAGES - **INHERITS** -> constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.STAGES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.LockTargetDisabler - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.LockTargetDisabler - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler.handleKeyEvent (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes.LockTargetDisabler - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler._isLockTargetDisabled (Runtime class dictionary)
- story_mode.avatar_input_handler.control_modes - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode (Runtime class __bases__)
- story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode - **DECLARES_METHOD** -> story_mode.avatar_input_handler.control_modes.AracdeMinefieldControleMode._createCamera (Runtime class dictionary)