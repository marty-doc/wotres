# AvatarInputHandler.remote_camera_sender

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.remote_camera_sender
- **Objects:** 194
- **Updated:** 2026-12-02 10:56:42

## Objects

### AvatarInputHandler.remote_camera_sender

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/remote_camera_sender.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "ArcadeAimingSystem", 
    "ArcadeControlMode", 
    "ArtyAimingSystem", 
    "ArtyControlMode", 
    "BigWorld", 
    "CTRL_MODES", 
    "DualGunAimingSystem", 
    "DualGunControlMode", 
    "InputHandlerCommand", 
    "MapCaseControlModeBase", 
    "RemoteCameraSender", 
    "SniperAimingSystem", 
    "SniperControlMode", 
    "StrategicAimingSystem", 
    "StrategicControlMode", 
    "TwinGunAimingSystem", 
    "TwinGunControlMode", 
    "absolute_import", 
    "g_systemEvents", 
    "weakref"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "addVolumeGroup", 
    "adjustDistanceFromFocus", 
    "aimMatrix", 
    "cursorShouldCheckCollisions", 
    "distanceFromFocus", 
    "enable", 
    "focusOnPos", 
    "getDesiredShotPoint", 
    "getPivotSettings", 
    "getShotPoint", 
    "getThirdPersonShotPoint", 
    "getZoom", 
    "handleMovement", 
    "idealMatrix", 
    "initAdvancedCollider", 
    "pitch", 
    "positionAboveVehicleProv", 
    "setAimingLimits", 
    "setAnglesRange", 
    "setDynamicCollisions", 
    "setMinDistanceForShotPointCalc", 
    "setPivotSettings", 
    "update", 
    "vehicleMProv", 
    "yaw"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.addVolumeGroup

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addVolumeGroup(self: BigWorld.ArcadeAimingSystem, arg0: ColliderVolumeGroup) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.adjustDistanceFromFocus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

adjustDistanceFromFocus(self: BigWorld.ArcadeAimingSystem, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.aimMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.cursorShouldCheckCollisions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cursorShouldCheckCollisions(self: BigWorld.ArcadeAimingSystem, shouldCheckCollisions: bool = True) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.distanceFromFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.ArcadeAimingSystem, targetPos: Optional[Vector3] = None, turretYaw: Optional[float] = None, gunPitch: Optional[float] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.ArcadeAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getPivotSettings(self: BigWorld.ArcadeAimingSystem) -> Tuple[float, float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getThirdPersonShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getThirdPersonShotPoint(self: BigWorld.ArcadeAimingSystem) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.ArcadeAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.idealMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.initAdvancedCollider

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

initAdvancedCollider(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.positionAboveVehicleProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAimingLimits

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setAimingLimits(self: BigWorld.ArcadeAimingSystem, limits: Optional[Vector2] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAnglesRange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setAnglesRange(self: BigWorld.ArcadeAimingSystem, arg0: Tuple[float, float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDynamicCollisions(self: BigWorld.ArcadeAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setMinDistanceForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMinDistanceForShotPointCalc(self: BigWorld.ArcadeAimingSystem, distance: Optional[float] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPivotSettings(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.ArcadeAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode._setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Battle Modes and Scenarios

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Battle Modes and Scenarios

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Battle Modes and Scenarios

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onChangeControlModeByScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.postmortemCamParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.updateTargetedEnemiesForGuns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "aimMatrix", 
    "aimPoint", 
    "direction", 
    "getDesiredShotPoint", 
    "hitPoint"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.ArtyAimingSystem, terrainOnlyCheck: bool = False) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TRAJECTORY_UPDATE_INTERVAL", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._TrajectoryControlMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.ArtyControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem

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

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: BigWorld.DualGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.DualGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.DualGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableAutoRotation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableAutoRotation(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableHorizontalStabilizerRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableHorizontalStabilizerRuntime(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.DualGunAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.forceFullStabilization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

forceFullStabilization(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.DualGunAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.DualGunAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onActiveGunChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onActiveGunChanged(self: BigWorld.DualGunAimingSystem, arg0: int, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: BigWorld.DualGunAimingSystem, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.DualGunAimingSystem, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.resetIdealDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetIdealDirection(self: BigWorld.DualGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.setTransitionTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTransitionTime(arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.DualGunAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.DualGunControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged", 
    "alwaysReceiveKeyEvents", 
    "handleKeyEvent", 
    "setForcedGuiControlMode"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunControlMode._CAMERA_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunControlMode._onActiveGunsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeGuns, switchDelay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.DualGunControlMode.alwaysReceiveKeyEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.DualGunControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.DualGunControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.InputHandlerCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.remote_camera_sender.InputHandlerCommand.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.InputHandlerCommand"
}

**Additional Topics:** Events and Handlers, Controls and Input, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "MODE_NAME", 
    "_AIM_MODE", 
    "_DISTANCE", 
    "_MODE_NAME", 
    "_MapCaseControlModeBase__getDesiredShotPoint", 
    "_MapCaseControlModeBase__tick", 
    "_PREFERED_POSITION", 
    "_ZOOMSWICHER_STATE", 
    "_clearAimingLimits", 
    "_createCamera", 
    "_dynamicObjectsCache", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera", 
    "_processSelection", 
    "_setAimingLimits", 
    "acceptsArcadeState", 
    "activateEquipment", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "deactivateCallback", 
    "destroy", 
    "disable", 
    "enable", 
    "equipmentID", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isManualBind", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "prevCtlMode", 
    "setAimingMode", 
    "setGUIVisible", 
    "turnOff", 
    "updateGunMarker"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._clearAimingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getCameraDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getPreferedPositionOnQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._initCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._processSelection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._setAimingLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.acceptsArcadeState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.activateEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.aimingMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.equipmentID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isManualBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.turnOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.updateGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.RemoteCameraSender

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_RemoteCameraSender__sendCameraData", 
    "destroy"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.remote_camera_sender.RemoteCameraSender._RemoteCameraSender__sendCameraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.RemoteCameraSender"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.remote_camera_sender.RemoteCameraSender.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.RemoteCameraSender"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getHullLockSetting", 
    "getShotPoint", 
    "getStabilizerSettings", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "hullLockSetting", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setHullLockSetting", 
    "setStabilizerSettings", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableAutoRotation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableHorizontalStabilizerRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.forceFullStabilization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getHullLockSetting

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getHullLockSetting() -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getStabilizerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStabilizerSettings() -> Tuple[bool, bool]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.resetIdealDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setHullLockSetting

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setHullLockSetting(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setStabilizerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setStabilizerSettings(arg0: bool, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.SniperAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BinocularsModeDesc", 
    "_BINOCULARS_MODE_SUFFIX", 
    "_LENS_EFFECTS_ENABLED", 
    "_SniperControlMode__guiSessionProvider", 
    "_SniperControlMode__isFullStabilizationRequired", 
    "_SniperControlMode__onDescriptorDevicesChanged", 
    "_SniperControlMode__setupBinoculars", 
    "_setupCamera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableLensEffects", 
    "enableSwitchAutorotationMode", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onAutorotationChanged", 
    "onChangeControlModeByScroll", 
    "onRecreateDevice", 
    "onSiegeStateChanged", 
    "recreateCamera", 
    "setForcedGuiControlMode", 
    "setObservedVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.BinocularsModeDesc

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

BinocularsModeDesc(background, distortion, rgbCube, greenOffset, blueOffset, aberrationRadius, distortionAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__isFullStabilizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__setupBinoculars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode._setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.remote_camera_sender.SniperControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.enableLensEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Visual Effects

### AvatarInputHandler.remote_camera_sender.SniperControlMode.enableSwitchAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.getPreferredAutorotationMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Battle Modes and Scenarios

### AvatarInputHandler.remote_camera_sender.SniperControlMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Aiming and Accuracy, Battle Modes and Scenarios

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onAutorotationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onChangeControlModeByScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Equipment and Consumables, Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newState, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.recreateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.SniperControlMode.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clampMinimalAimingRadius", 
    "disable", 
    "getCamYaw", 
    "handleMovement", 
    "setParallaxModeEnabled", 
    "updateTargetPos", 
    "updateYaw"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.clampMinimalAimingRadius

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clampMinimalAimingRadius(self: BigWorld.StrategicAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.StrategicAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.getCamYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getCamYaw(self: BigWorld.StrategicAimingSystem) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.StrategicAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.setParallaxModeEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setParallaxModeEnabled(self: BigWorld.StrategicAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateTargetPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateTargetPos(self: BigWorld.StrategicAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

updateYaw(self: BigWorld.StrategicAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.StrategicControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StrategicControlMode__handleRepeatKeyEvent", 
    "_TRAJECTORY_UPDATE_INTERVAL", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._TrajectoryControlMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicControlMode"
}

**Additional Topics:** Events and Handlers, Controls and Input, Battle Modes and Scenarios, Client-Server Communication

### AvatarInputHandler.remote_camera_sender.StrategicControlMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.StrategicControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem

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
    "BigWorld.DualGunAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: BigWorld.TwinGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.TwinGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.TwinGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableAutoRotation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableAutoRotation(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableHorizontalStabilizerRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableHorizontalStabilizerRuntime(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.TwinGunAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.forceFullStabilization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

forceFullStabilization(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.TwinGunAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.TwinGunAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onActiveGunChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onActiveGunChanged(self: BigWorld.TwinGunAimingSystem, arg0: List[int], arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: BigWorld.TwinGunAimingSystem, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.TwinGunAimingSystem, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.resetIdealDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetIdealDirection(self: BigWorld.TwinGunAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.setTransitionTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTransitionTime(arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.TwinGunAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.remote_camera_sender.TwinGunControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunControlMode._CAMERA_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.TwinGunControlMode._onActiveGunsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeGuns, switchDelay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunControlMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.remote_camera_sender.g_systemEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.cursorShouldCheckCollisions (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAnglesRange (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.positionAboveVehicleProv (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.pitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getThirdPersonShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.initAdvancedCollider (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setMinDistanceForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.adjustDistanceFromFocus (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.yaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.addVolumeGroup (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.distanceFromFocus (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.idealMatrix (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.TwinGunControlMode - **INHERITS** -> AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.TwinGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunControlMode._CAMERA_CLS (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender - **IMPORTS** -> weakref (Runtime module namespace reference)
- AvatarInputHandler.remote_camera_sender - **EXPOSES_RUNTIME_INSTANCE** -> system_events.SystemEvents (Instance found in module global namespace)
- AvatarInputHandler.remote_camera_sender.InputHandlerCommand - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.InputHandlerCommand - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode - **INHERITS** -> AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode - **INHERITS** -> AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunControlMode._CAMERA_CLS (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.DualGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **INHERITS** -> BigWorld.DualGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__setupBinoculars (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__isFullStabilizationRequired (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.enableLensEffects (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.BinocularsModeDesc (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.create (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.recreateCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.SniperControlMode.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **INHERITS** -> BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateTargetPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateYaw (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.getCamYaw (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.clampMinimalAimingRadius (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.setParallaxModeEnabled (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **INHERITS** -> AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.create (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArcadeControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyControlMode - **INHERITS** -> AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArtyControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArtyControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyControlMode - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArtyControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem - **INHERITS** -> BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.hitPoint (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimPoint (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.direction (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isManualBind (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.acceptsArcadeState (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.create (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__tick (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.turnOff (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isEnabled (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.equipmentID (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.camera (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._createCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._clearAimingLimits (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._initCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.activateEquipment (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._processSelection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.aimingMode (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_PROPERTY** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.RemoteCameraSender - **INHERITS** -> AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.RemoteCameraSender - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.RemoteCameraSender.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.RemoteCameraSender - **DECLARES_METHOD** -> AvatarInputHandler.remote_camera_sender.RemoteCameraSender._RemoteCameraSender__sendCameraData (Runtime class dictionary)