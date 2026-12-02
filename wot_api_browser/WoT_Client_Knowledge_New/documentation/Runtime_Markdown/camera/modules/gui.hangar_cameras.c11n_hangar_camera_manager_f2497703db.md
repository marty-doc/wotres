# gui.hangar_cameras.c11n_hangar_camera_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras.c11n_hangar_camera_manager
- **Objects:** 189
- **Updated:** 2026-12-02 11:05:55

## Objects

### gui.hangar_cameras.c11n_hangar_camera_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/c11n_hangar_camera_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BigWorld", 
    "C11nCameraModes", 
    "C11nHangarCameraManager", 
    "CGF", 
    "CUSTOMIZATION_CAMERA_NAME", 
    "DOFParams", 
    "EASING_TRANSITION_DURATION", 
    "GUI_ITEM_TYPE", 
    "HangarCameraSystem", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ISettingsCore", 
    "Math", 
    "TankPartIndexes", 
    "TankPartNames", 
    "TimeDeltaMeter", 
    "_ATTACHMENT_MAX_PITCH", 
    "_CLOSE_DIST_CONSTRAINTS", 
    "_PROJECTION_DECALS_DIR_CLIP_COS", 
    "_STYLE_INFO_MAX_CAMERA_DIST", 
    "_STYLE_INFO_MAX_VEHICLE_HEIGHT", 
    "_STYLE_INFO_MAX_VEHICLE_WIDTH", 
    "_STYLE_INFO_PITCH", 
    "_STYLE_INFO_VEHICLE_SCREEN_X_SHIFT", 
    "_STYLE_INFO_YAW", 
    "_VERTICAL_EPSILON", 
    "_VERTICAL_OFFSET", 
    "_WORLD_UP", 
    "copy", 
    "dependency", 
    "extendBoundingBox", 
    "getCenterFromBox", 
    "isLowPreset", 
    "math", 
    "math_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nCameraModes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANCHOR", 
    "EMBLEM", 
    "PREVIEW", 
    "START_STATE", 
    "STYLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_C11nHangarCameraManager__getCameraYawPitch", 
    "_C11nHangarCameraManager__getStyleInfoDOFParams", 
    "_C11nHangarCameraManager__rotateTurretAndGun", 
    "_hangarSpace", 
    "_service", 
    "_settingsCore", 
    "currentMode", 
    "enableMovementByMouse", 
    "fini", 
    "init", 
    "isStyleInfo", 
    "locateCameraOnAnchor", 
    "locateCameraOnDecal", 
    "locateCameraToStyleInfoPreview", 
    "resetCustomizationCamera", 
    "vEntity"
  ], 
  "bases": [
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Turrets and Guns

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.currentMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Controls and Input

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.isStyleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnAnchor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnDecal

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraToStyleInfoPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.resetCustomizationCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.vEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.CUSTOMIZATION_CAMERA_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Customization

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DOFParams(nearStart, nearDist, farStart, farDist)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "farDist", 
    "farStart", 
    "nearDist", 
    "nearStart"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DOFParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DOFParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.EASING_TRANSITION_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Controls and Input

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Platform and System Integration

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Equipment and Consumables

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Damage and Destruction, Equipment and Consumables

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._ATTACHMENT_MAX_PITCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.523598775598

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._PROJECTION_DECALS_DIR_CLIP_COS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_MAX_CAMERA_DIST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_MAX_VEHICLE_HEIGHT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_MAX_VEHICLE_WIDTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.45

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_PITCH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-0.0872664625997

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_VEHICLE_SCREEN_X_SHIFT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.333333333333

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._STYLE_INFO_YAW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-2.35619449019

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager._VERTICAL_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.extendBoundingBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.getCenterFromBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aabb)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.c11n_hangar_camera_manager.isLowPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._make (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farStart (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.farDist (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._replace (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams._asdict (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearStart (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.DOFParams.nearDist (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.buyItems (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.fini (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.createCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyles (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPaints (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItems (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCtx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ICustomizationService.sellItem (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getCameraYawPitch (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.resetCustomizationCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.vEntity (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.currentMode (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.fini (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.isStyleInfo (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__rotateTurretAndGun (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager._C11nHangarCameraManager__getStyleInfoDOFParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnDecal (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraOnAnchor (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.locateCameraToStyleInfoPreview (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.C11nHangarCameraManager.enableMovementByMouse (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.TankPartIndexes.getName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> math (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.update (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.tick (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.space (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.init (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.destroy (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isPremium (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceID (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spacePath (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.inited (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames - **DECLARES_METHOD** -> gui.hangar_cameras.c11n_hangar_camera_manager.TankPartNames.getIdx (Runtime class dictionary)
- gui.hangar_cameras.c11n_hangar_camera_manager.C11nCameraModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.c11n_hangar_camera_manager - **IMPORTS** -> BigWorld (Runtime module namespace reference)