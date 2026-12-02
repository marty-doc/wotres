# gui.subhangar.subhangar_observer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.subhangar.subhangar_observer
- **Objects:** 114
- **Updated:** 2026-12-02 11:17:39

## Objects

### gui.subhangar.subhangar_observer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/subhangar/subhangar_observer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BaseStateObserver", 
    "CGF", 
    "Hangar", 
    "HangarCameraSystem", 
    "IHangarSpace", 
    "Math", 
    "ResMgr", 
    "SubhangarActivationConfig", 
    "SubhangarObserver", 
    "SubhangarStateGroupConfigProvider", 
    "T", 
    "_CONFIG_PATH", 
    "_GroupConfig", 
    "_SubhangarConfig", 
    "_logger", 
    "dependency", 
    "first", 
    "getVehicleAABB", 
    "hangarVehicleAABB", 
    "logging", 
    "namedtuple", 
    "selectItemByTankSize", 
    "selectItemByTankSizeBase", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.HangarCameraSystem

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

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Entities and Components, Equipment and Consumables

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Events and Handlers, User Interface, Camera and View, Equipment and Consumables

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Events and Handlers

### gui.subhangar.subhangar_observer.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.subhangar.subhangar_observer.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.subhangar.subhangar_observer.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.subhangar.subhangar_observer.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.SubhangarActivationConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SubhangarActivationConfig(subHangar, state, cameraMover, environmentName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cameraMover", 
    "environmentName", 
    "state", 
    "subHangar"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.SubhangarActivationConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarActivationConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SubhangarActivationConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarActivationConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SubhangarActivationConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.cameraMover

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.environmentName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.subHangar

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SubhangarObserver__configureSubHangars", 
    "_SubhangarObserver__hangarSpace", 
    "_SubhangarObserver__navigationsFinished", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__configureSubHangars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__navigationsFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.T

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

spaces/subhangars.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, File System and Packages, User Interface

### gui.subhangar.subhangar_observer._GroupConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_GroupConfig(name, defaultCamera)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "defaultCamera", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer._GroupConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._GroupConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _GroupConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._GroupConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _GroupConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._GroupConfig.defaultCamera

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer._GroupConfig.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._SubhangarConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getStates", 
    "_parseConfig", 
    "getGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._SubhangarConfig._getStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawString)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer._SubhangarConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._SubhangarConfig._parseConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer._SubhangarConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._SubhangarConfig.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateGroups)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.subhangar.subhangar_observer._SubhangarConfig"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer._logger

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.getVehicleAABB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collisions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.hangarVehicleAABB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Events and Handlers, User Interface

### gui.subhangar.subhangar_observer.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.subhangar.subhangar_observer.selectItemByTankSizeBase

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

## Relationships

- gui.subhangar.subhangar_observer.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.BaseStateObserver.clear (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig.environmentName (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig._make (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig.cameraMover (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig._replace (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig._asdict (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig.state (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.SubhangarActivationConfig.subHangar (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.subhangar.subhangar_observer.SubhangarObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__configureSubHangars (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarObserver.onExitState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarObserver.clear (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarObserver.onEnterState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__navigationsFinished (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarObserver.isObservingState (Runtime class dictionary)
- gui.subhangar.subhangar_observer - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.subhangar.subhangar_observer._SubhangarConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer._SubhangarConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer._SubhangarConfig.getGroups (Runtime class dictionary)
- gui.subhangar.subhangar_observer._SubhangarConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer._SubhangarConfig._getStates (Runtime class dictionary)
- gui.subhangar.subhangar_observer._SubhangarConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer._SubhangarConfig._parseConfig (Runtime class dictionary)
- gui.subhangar.subhangar_observer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.update (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.tick (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.subhangar.subhangar_observer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.subhangar.subhangar_observer._GroupConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.subhangar.subhangar_observer._GroupConfig - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer._GroupConfig.name (Runtime property descriptor)
- gui.subhangar.subhangar_observer._GroupConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer._GroupConfig._make (Runtime class dictionary)
- gui.subhangar.subhangar_observer._GroupConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer._GroupConfig._replace (Runtime class dictionary)
- gui.subhangar.subhangar_observer._GroupConfig - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer._GroupConfig._asdict (Runtime class dictionary)
- gui.subhangar.subhangar_observer._GroupConfig - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer._GroupConfig.defaultCamera (Runtime property descriptor)
- gui.subhangar.subhangar_observer - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.subhangar.subhangar_observer - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.subhangar.subhangar_observer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.subhangar.subhangar_observer.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.space (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.init (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.destroy (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.isPremium (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.spaceID (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.spacePath (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.inited (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_PROPERTY** -> gui.subhangar.subhangar_observer.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.subhangar.subhangar_observer - **IMPORTS** -> Hangar (Runtime module namespace reference)