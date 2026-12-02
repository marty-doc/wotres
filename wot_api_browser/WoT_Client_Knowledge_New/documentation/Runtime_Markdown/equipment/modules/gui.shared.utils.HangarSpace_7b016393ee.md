# gui.shared.utils.HangarSpace

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.HangarSpace
- **Objects:** 298
- **Updated:** 2026-12-02 11:17:22

## Objects

### gui.shared.utils.HangarSpace

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/HangarSpace.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AvatarInputHandler", 
    "BattleMetricsLogger", 
    "BigWorld", 
    "BoundMethodWeakref", 
    "CGF", 
    "CameraMovementStates", 
    "ClientHangarSpace", 
    "Event", 
    "HANGAR_LOADING_STATE", 
    "HangarCameraSystem", 
    "HangarMetricsLogger", 
    "HangarSpace", 
    "HangarVideoCameraController", 
    "IAppLoader", 
    "IGameSessionController", 
    "IHangarSpace", 
    "IHangarSpaceSwitchController", 
    "IIGRController", 
    "IS_DEVELOPMENT", 
    "IStatisticsCollector", 
    "InputHandler", 
    "Keys", 
    "LOG_DEBUG", 
    "Math", 
    "Milestones", 
    "Queue", 
    "ResMgr", 
    "VideoCamera", 
    "Waiting", 
    "_CTRL_FLAG", 
    "_Q_CHECK_DELAY", 
    "_execute_after_hangar_space_inited", 
    "absolute_import", 
    "app_settings", 
    "constants", 
    "dependency", 
    "events", 
    "g_critMemHandler", 
    "g_eventBus", 
    "g_execute_after_hangar_space_inited", 
    "g_keyEventHandlers", 
    "g_mouseEventHandlers", 
    "g_playerEvents", 
    "partial", 
    "uniprof", 
    "weakref", 
    "wraps"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.BattleMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log", 
    "statsCollector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Logic, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.BattleMetricsLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.BattleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.BattleMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.BattleMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics, Statistics and Analytics, Battle Logic, User Interface

### gui.shared.utils.HangarSpace.BoundMethodWeakref

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.shared.utils.HangarSpace.ClientHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_ClientHangarSpace__closeOptimizedRegion", 
    "_ClientHangarSpace__destroy", 
    "_ClientHangarSpace__waitLoadingSpace", 
    "create", 
    "destroy", 
    "epicController", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getSpace", 
    "getSpaceID", 
    "getVehicleEntity", 
    "igrCtrl", 
    "itemsFactory", 
    "mapActivities", 
    "moveVehicleTo", 
    "recreateVehicle", 
    "removeVehicle", 
    "setVehicleSelectable", 
    "settingsCore", 
    "spaceLoaded", 
    "spaceLoading", 
    "spacePath", 
    "turretAndGunAngles", 
    "updateAnchorsParams", 
    "updateVehicleCustomization", 
    "updateVehicleDescriptor", 
    "vehicleEntityId", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__closeOptimizedRegion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__waitLoadingSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.getSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, User Interface

### gui.shared.utils.HangarSpace.ClientHangarSpace.moveVehicleTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.ClientHangarSpace.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.ClientHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.ClientHangarSpace.setVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Hangar and Garage, Client-Server Communication, Vehicle Customization, User Interface

### gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.ClientHangarSpace.vehicleEntityId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, User Interface

### gui.shared.utils.HangarSpace.ClientHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.ClientHangarSpace"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarCameraSystem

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

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Entities and Components, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Events and Handlers, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Controls and Input

### gui.shared.utils.HangarSpace.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.HangarMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_defaultLogger", 
    "_loggers", 
    "initialize", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.shared.utils.HangarSpace.HangarMetricsLogger.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.shared.utils.HangarSpace.HangarMetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarMetricsLogger"
}

**Additional Topics:** Logging and Diagnostics, Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_HangarSpace__delayedRecreate", 
    "_HangarSpace__delayedRefresh", 
    "_HangarSpace__handleKeyEvent", 
    "_HangarSpace__logStatistics", 
    "_HangarSpace__onNotifyCursorOver3dScene", 
    "_HangarSpace__spaceDone", 
    "_HangarSpace__unlockVehicleOnDel", 
    "_changeDone", 
    "destroy", 
    "gameSession", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "hangarSwitchController", 
    "igrCtrl", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onPremiumChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setEnvironment", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "statsCollector", 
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
    "skeletons.gui.shared.utils.IHangarSpace"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRecreate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descriptor, modelState, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Timers and Scheduling

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Timers and Scheduling

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Controls and Input

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__logStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__spaceDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__unlockVehicleOnDel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace._changeDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.shared.utils.HangarSpace.HangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.HangarSpace.HangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.HangarSpace.HangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, environment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Maps and Environment

### gui.shared.utils.HangarSpace.HangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.shared.utils.HangarSpace.HangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.HangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarVideoCameraController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HangarVideoCameraController__disableVideoCamera", 
    "_HangarVideoCameraController__enableVideoCamera", 
    "_HangarVideoCameraController__setEnabled", 
    "appLoader", 
    "destroy", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "hangarSpace", 
    "init", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarVideoCameraController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, User Interface

### gui.shared.utils.HangarSpace.HangarVideoCameraController.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Events and Handlers, User Interface

### gui.shared.utils.HangarSpace.HangarVideoCameraController.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Events and Handlers, User Interface

### gui.shared.utils.HangarSpace.HangarVideoCameraController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.HangarVideoCameraController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### gui.shared.utils.HangarSpace.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### gui.shared.utils.HangarSpace.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### gui.shared.utils.HangarSpace.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.shared.utils.HangarSpace.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### gui.shared.utils.HangarSpace.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.shared.utils.HangarSpace.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.HangarSpace.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.HangarSpace.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Python API and Object Model

### gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.HangarSpace.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpaceSwitchController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.hangarSpaceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.lockHangarOverride

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sceneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IHangarSpaceSwitchController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IIGRController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IIGRController.getRoomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IIGRController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IIGRController.getXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IIGRController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### gui.shared.utils.HangarSpace.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Milestones"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Queue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_get", 
    "_init", 
    "_put", 
    "_qsize", 
    "empty", 
    "full", 
    "get", 
    "get_nowait", 
    "join", 
    "put", 
    "put_nowait", 
    "qsize", 
    "task_done"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue._init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxsize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue._put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue._qsize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.empty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.get_nowait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.put

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.put_nowait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.qsize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.Queue.task_done

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Queue"
}

**Additional Topics:** User Interface, Hangar and Garage, Matchmaker and Matchmaking

### gui.shared.utils.HangarSpace.VideoCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VideoCamera__calcCurrentDeltaAdjusted", 
    "_VideoCamera__calcFov", 
    "_VideoCamera__clampPR", 
    "_VideoCamera__clampYPR", 
    "_VideoCamera__getAlignedToPointPosition", 
    "_VideoCamera__getLookAtYPR", 
    "_VideoCamera__getMovementDirections", 
    "_VideoCamera__inertialMovement", 
    "_VideoCamera__processBindToVehicleKey", 
    "_VideoCamera__resetSenses", 
    "_VideoCamera__simpleMovement", 
    "_VideoCamera__switchBind", 
    "_VideoCamera__toggleView", 
    "_VideoCamera__updateSenses", 
    "_alignHeightUpdate", 
    "_checkSpaceBounds", 
    "_handleCollision", 
    "_handleKeySwitches", 
    "_handleMoveAndSensitivityKeys", 
    "_readCfg", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readZoomSettings", 
    "_setupCameraViewProvider", 
    "_update", 
    "applyImpulse", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "getBasisMProv", 
    "getCameraTransition", 
    "getReasonsAffectCameraDirectly", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "position", 
    "resetMovement", 
    "setViewMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ypr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampYPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ypr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getAlignedToPointPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rotationMat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getLookAtYPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lookAtPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getMovementDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__inertialMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__processBindToVehicleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Platform and System Integration

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__resetSenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__simpleMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__switchBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__toggleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** User Interface, Camera and View, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__updateSenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._alignHeightUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentPosition, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._checkSpaceBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPos, endPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._handleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._handleKeySwitches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._handleMoveAndSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._readMovementSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Resources and Configuration

### gui.shared.utils.HangarSpace.VideoCamera._readRotationSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, rotationMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Resources and Configuration

### gui.shared.utils.HangarSpace.VideoCamera._readZoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, zoomMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._setupCameraViewProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yprRotation, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** User Interface, Camera and View, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.getAlignerToLandClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.getBasisMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.getCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.VideoCamera.resetMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Vehicle Physics and Movement

### gui.shared.utils.HangarSpace.VideoCamera.setViewMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.VideoCamera"
}

**Additional Topics:** User Interface, Camera and View, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace._CTRL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace._Q_CHECK_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Hangar and Garage, Timers and Scheduling

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_execute_after_hangar_space_inited__queue", 
    "checkConditionForExit", 
    "delayCall", 
    "hangarSpace", 
    "storeData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.checkConditionForExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace._execute_after_hangar_space_inited"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.delayCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace._execute_after_hangar_space_inited"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Timers and Scheduling

### gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.storeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.HangarSpace._execute_after_hangar_space_inited"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.HangarSpace.g_critMemHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.g_execute_after_hangar_space_inited

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.shared.utils.HangarSpace.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.shared.utils.HangarSpace.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.reset (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.stop (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IStatisticsCollector.update (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.fini (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.start (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IStatisticsCollector - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IGameSessionController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IGameSessionController.isAdult (Runtime property descriptor)
- gui.shared.utils.HangarSpace.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.VideoCamera - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- gui.shared.utils.HangarSpace.VideoCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.shared.utils.HangarSpace.VideoCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.handleKeyEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__processBindToVehicleKey (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__switchBind (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.getAlignerToLandClass (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._handleKeySwitches (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.handleMouseEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._handleCollision (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._checkSpaceBounds (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__resetSenses (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.applyImpulse (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__toggleView (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._alignHeightUpdate (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._setupCameraViewProvider (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.create (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._handleMoveAndSensitivityKeys (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.getBasisMProv (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampPR (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__updateSenses (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__inertialMovement (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.enable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._readCfg (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._update (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.disable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__clampYPR (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getLookAtYPR (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.resetMovement (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._readZoomSettings (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.setViewMatrix (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._readMovementSettings (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getMovementDirections (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__simpleMovement (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__getAlignedToPointPosition (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.VideoCamera.position (Runtime property descriptor)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._readRotationSettings (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera._VideoCamera__calcFov (Runtime class dictionary)
- gui.shared.utils.HangarSpace.VideoCamera - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.VideoCamera.getCameraTransition (Runtime class dictionary)
- gui.shared.utils.HangarSpace.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.isOpened (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.rollback (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.show (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.snapshort (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.close (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.hide (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.resume (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.isVisible (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.suspend (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Waiting - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.recreateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoaded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.setVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.ClientHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.ClientHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.updateVehicleCustomization (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.create (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.ClientHangarSpace.vehicleEntityId (Runtime property descriptor)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.getSpaceID (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__waitLoadingSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.getSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__closeOptimizedRegion (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.moveVehicleTo (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace._ClientHangarSpace__destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.ClientHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.ClientHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.shared.utils.HangarSpace - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.HangarMetricsLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarMetricsLogger - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarMetricsLogger.log (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarMetricsLogger - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarMetricsLogger.initialize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController.handleKeyEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarVideoCameraController.isEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController.handleMouseEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController._HangarVideoCameraController__setEnabled (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarVideoCameraController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarVideoCameraController.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.storeData (Runtime class dictionary)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.checkConditionForExit (Runtime class dictionary)
- gui.shared.utils.HangarSpace._execute_after_hangar_space_inited - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace._execute_after_hangar_space_inited.delayCall (Runtime class dictionary)
- gui.shared.utils.HangarSpace - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.space (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.isPremium (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.spaceID (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.inited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.utils.HangarSpace.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace - **IMPORTS** -> gui.app_loader.settings (Runtime module namespace reference)
- gui.shared.utils.HangarSpace - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.shared.utils.HangarSpace - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.shared.utils.HangarSpace.Milestones - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Milestones._member_type_ (Runtime class dictionary)
- gui.shared.utils.HangarSpace - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IHangarSpaceSwitchController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IHangarSpaceSwitchController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IHangarSpaceSwitchController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.qsize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.join (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.get_nowait (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue._put (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.get (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.task_done (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue._init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue._get (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.full (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.empty (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.put_nowait (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue.put (Runtime class dictionary)
- gui.shared.utils.HangarSpace.Queue - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.Queue._qsize (Runtime class dictionary)
- gui.shared.utils.HangarSpace - **IMPORTS** -> AvatarInputHandler (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.BattleMetricsLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.BattleMetricsLogger - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.BattleMetricsLogger.log (Runtime class dictionary)
- gui.shared.utils.HangarSpace.BattleMetricsLogger - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.BattleMetricsLogger.initialize (Runtime class dictionary)
- gui.shared.utils.HangarSpace.BoundMethodWeakref - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.utils.HangarSpace - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.update (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.tick (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarCameraSystem - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **INHERITS** -> skeletons.gui.shared.utils.IHangarSpace (Runtime class __bases__)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__handleKeyEvent (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.spaceID (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.setEnvironment (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRecreate (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.space (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__logStatistics (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.isPremium (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__spaceDone (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._changeDone (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__unlockVehicleOnDel (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__delayedRefresh (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace._HangarSpace__onNotifyCursorOver3dScene (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.inited (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.HangarSpace.HangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.updateVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.HangarSpace - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.HangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IIGRController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IIGRController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IIGRController.getXPFactor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IIGRController - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IIGRController.getRoomType (Runtime class dictionary)
- gui.shared.utils.HangarSpace._CTRL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.shared.utils.HangarSpace - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.shared.utils.HangarSpace - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.HangarSpace.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.fini (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.init (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.utils.HangarSpace.IAppLoader - **DECLARES_METHOD** -> gui.shared.utils.HangarSpace.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.utils.HangarSpace - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.shared.utils.HangarSpace - **IMPORTS** -> Event (Runtime module namespace reference)