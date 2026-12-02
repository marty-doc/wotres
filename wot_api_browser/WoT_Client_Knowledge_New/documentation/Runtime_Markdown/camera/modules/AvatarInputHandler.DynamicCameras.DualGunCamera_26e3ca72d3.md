# AvatarInputHandler.DynamicCameras.DualGunCamera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.DualGunCamera
- **Objects:** 73
- **Updated:** 2026-12-02 10:56:38

## Objects

### AvatarInputHandler.DynamicCameras.DualGunCamera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/DualGunCamera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "DualGunAimingSystem", 
    "DualGunAimingSystemRemote", 
    "DualGunCamera", 
    "SniperCamera", 
    "absolute_import", 
    "getCameraAsSettingsHolder"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "onActiveGunChanged", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setTransitionTime", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: BigWorld.DualGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Entities and Components

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.DualGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.DualGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableAutoRotation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableAutoRotation(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableHorizontalStabilizerRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableHorizontalStabilizerRuntime(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.DualGunAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.forceFullStabilization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

forceFullStabilization(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.DualGunAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.DualGunAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onActiveGunChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onActiveGunChanged(self: BigWorld.DualGunAimingSystem, arg0: int, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: BigWorld.DualGunAimingSystem, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.DualGunAimingSystem, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.resetIdealDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetIdealDirection(self: BigWorld.DualGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.setTransitionTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTransitionTime(arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.DualGunAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "disable", 
    "enable", 
    "handleMovement", 
    "overrideZoom", 
    "update"
  ], 
  "bases": [
    "BigWorld.DualGunAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.DualGunAimingSystemRemote) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.DualGunAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.DualGunAimingSystemRemote, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.DualGunAimingSystemRemote, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.DualGunAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_aimingSystemClass", 
    "_readConfigs"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._aimingSystemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_DEFAULT_CLIP_PLANE_SCALE", 
    "_DEFAULT_FOV", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_SNIPER_ZOOM_LEVEL", 
    "_SniperCamera__aimOffset", 
    "_SniperCamera__applyNoiseImpulse", 
    "_SniperCamera__applySerializedZoom", 
    "_SniperCamera__applyZoom", 
    "_SniperCamera__calcAimOffset", 
    "_SniperCamera__calcCurOscillatorAcceleration", 
    "_SniperCamera__cameraUpdate", 
    "_SniperCamera__getZooms", 
    "_SniperCamera__isPositionUnderwater", 
    "_SniperCamera__rotateAndZoom", 
    "_SniperCamera__setupCamera", 
    "_SniperCamera__setupZoom", 
    "_SniperCamera__showVehicle", 
    "_SniperCamera__updateCrosshairMatrix", 
    "_SniperCamera__updateOscillators", 
    "_SniperCamera__updateZoom", 
    "_SniperCamera__waitVehicle", 
    "_SniperCamera__zoomFactor", 
    "_aimingSystemClass", 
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
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "isCameraDynamic", 
    "onRecreateDevice", 
    "reload", 
    "setMaxZoom", 
    "setSniperZoomSettings", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applySerializedZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__getZooms

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__isPositionUnderwater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__rotateAndZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateCrosshairMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__waitVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._aimingSystemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos, saveZoom)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Entities and Components, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setMaxZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setSniperZoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.DualGunCamera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setMaxZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__waitVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__isPositionUnderwater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setSniperZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__rotateAndZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateCrosshairMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applySerializedZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__getZooms (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__showVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote - **INHERITS** -> BigWorld.DualGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera - **IMPORTS** -> BigWorld (Runtime module namespace reference)