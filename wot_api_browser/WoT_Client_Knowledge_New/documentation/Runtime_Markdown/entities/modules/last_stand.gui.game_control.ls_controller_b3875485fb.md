# last_stand.gui.game_control.ls_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:20:34

## Objects

### last_stand.gui.game_control.ls_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "CGF", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "FORBIDDEN_VEHICLE_TAGS", 
    "FUNCTIONAL_FLAG", 
    "HangarCameraSystem", 
    "IGlobalListener", 
    "IHangarLoadingController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILSController", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IReferralProgramController", 
    "LAST_STAND_GAME_PARAMS_KEY", 
    "LSController", 
    "LS_SOUND_REMAPPING", 
    "Notifiable", 
    "NotificationPriorityLevel", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PerformanceAnalyzerMixin", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "REQ_CRITERIA", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "SystemMessages", 
    "WWISE", 
    "WindowLayer", 
    "_LSConfig", 
    "_VehiclesConfig", 
    "absolute_import", 
    "adisp", 
    "backport", 
    "closeViewsByID", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "makeTupleByDict", 
    "namedtuple", 
    "prbEntityProperty", 
    "showHangar", 
    "showMainHangar", 
    "showPromoWindowView", 
    "time_utils", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.HangarCameraSystem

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

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Events and Handlers

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IGlobalListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.IHangarLoadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isHangarLoadedAfterLogin", 
    "onHangarLoadedAfterLogin"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarLoadingController.isHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarLoadingController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace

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

### last_stand.gui.game_control.ls_controller.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

### last_stand.gui.game_control.ls_controller.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

### last_stand.gui.game_control.ls_controller.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### last_stand.gui.game_control.ls_controller.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### last_stand.gui.game_control.ls_controller.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_controller.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILimitedUIController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Progression and Economy

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.ILootBoxSystemController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_controller.IReferralProgramController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IReferralProgramController.getBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IReferralProgramController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IReferralProgramController.isFirstIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IReferralProgramController.isNewReferralSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IReferralProgramController.setReferralHardDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDisabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.IReferralProgramController.updateBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.IReferralProgramController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LAST_STAND_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

last_stand_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_LSController__clear", 
    "_LSController__closeLSViews", 
    "_LSController__getQueueTypeLocalizedName", 
    "_LSController__getTimer", 
    "_LSController__hangarLoadingController", 
    "_LSController__hangarSpace", 
    "_LSController__itemsCache", 
    "_LSController__limitedUIController", 
    "_LSController__lobbyContext", 
    "_LSController__lootBoxes", 
    "_LSController__onHangarLoadedAfterLogin", 
    "_LSController__onSelectVehicleInHangar", 
    "_LSController__onServerSettingsChanged", 
    "_LSController__referralCtrl", 
    "_LSController__selectMode", 
    "_LSController__timerUpdate", 
    "_LSController__updateLastStandSettings", 
    "_LSController__updateStates", 
    "fini", 
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "init", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onPrbEntitySwitched", 
    "openHangar", 
    "prbEntity", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "last_stand.skeletons.ls_controller.ILSController", 
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController._LSController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController._LSController__closeLSViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_controller.LSController._LSController__getQueueTypeLocalizedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (queueType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.ls_controller.LSController._LSController__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.game_control.ls_controller.LSController._LSController__onHangarLoadedAfterLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.LSController._LSController__onSelectVehicleInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### last_stand.gui.game_control.ls_controller.LSController._LSController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.LSController._LSController__selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController._LSController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.game_control.ls_controller.LSController._LSController__updateLastStandSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_controller.LSController._LSController__updateStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.LSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.LSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.LSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller.LSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.LSController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_controller.LSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.LSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_controller.LSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.LSController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.LSController.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.LSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.LS_SOUND_REMAPPING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

last_stand_remapping

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.Notifiable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.Notifiable.addNotificator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.Notifiable.addNotificators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *notificators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.Notifiable.clearNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_controller.Notifiable.startNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_controller.Notifiable.stopNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.Notifiable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_controller.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_controller.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_controller.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PerformanceAnalyzerMixin__analyzeClientSystem", 
    "_PerformanceAnalyzerMixin__performanceGroup", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin._PerformanceAnalyzerMixin__analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupLimitMap, defaultGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### last_stand.gui.game_control.ls_controller.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### last_stand.gui.game_control.ls_controller.SeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### last_stand.gui.game_control.ls_controller.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### last_stand.gui.game_control.ls_controller.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### last_stand.gui.game_control.ls_controller.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SeasonProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller.SimpleNotifier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.game_control.ls_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_controller._LSConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "asDict", 
    "defaults", 
    "replace"
  ], 
  "bases": [
    "last_stand.gui.game_control.ls_controller._LSConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller._LSConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller._LSConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller._LSConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller._LSConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller._LSConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller._LSConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_controller._VehiclesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_VehiclesConfig(allowedVehicles, allowedLevels, forbiddenClassTags, forbiddenVehicles)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "allowedLevels", 
    "allowedVehicles", 
    "forbiddenClassTags", 
    "forbiddenVehicles"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _VehiclesConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _VehiclesConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig.allowedLevels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig.allowedVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig.forbiddenClassTags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller._VehiclesConfig.forbiddenVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_controller._VehiclesConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### last_stand.gui.game_control.ls_controller.closeViewsByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### last_stand.gui.game_control.ls_controller.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_controller.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.showMainHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.game_control.ls_controller.showPromoWindowView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### last_stand.gui.game_control.ls_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- last_stand.gui.game_control.ls_controller - **IMPORTS** -> CGF (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._createSeason (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getTimer (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.hasAnySeason (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._getHostList (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.isFrozen (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getAllSeasons (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.isNotSet (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getNextSeason (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getSeason (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.SeasonProvider - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IHangarLoadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IHangarLoadingController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarLoadingController.isHangarLoadedAfterLogin (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> WWISE (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin._PerformanceAnalyzerMixin__analyzeClientSystem (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.PerformanceAnalyzerMixin.getPerformanceGroup (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller.FUNCTIONAL_FLAG - **INHERITS** -> gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.FUNCTIONAL_FLAG - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.useStats (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.eventNames (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.setSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isActive (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBox (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILootBoxSystemController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller._LSConfig - **INHERITS** -> last_stand.gui.game_control.ls_controller._LSConfig (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller._LSConfig - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller._LSConfig.asDict (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller._LSConfig - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller._LSConfig.defaults (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller._LSConfig - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller._LSConfig.replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.NotificationPriorityLevel - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.getAnchorParams (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.isModelLoaded (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.removeVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.visibilityMask (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.space (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.refreshSpace (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.destroy (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.isPremium (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.spaceInited (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.spaceID (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.spacePath (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.spaceLoading (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.inited (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IHangarSpace.videoCameraController (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IHangarSpace - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IHangarSpace.updateVehicle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.SimpleNotifier - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller._VehiclesConfig._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller._VehiclesConfig.forbiddenClassTags (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller._VehiclesConfig._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller._VehiclesConfig._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller._VehiclesConfig.allowedVehicles (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller._VehiclesConfig.allowedLevels (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller._VehiclesConfig - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller._VehiclesConfig.forbiddenVehicles (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILobbyContext - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IGlobalListener - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.setMinDist (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.activateCamera (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.cameraExists (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.moveCamera (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.tick (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.switchToTank (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.HangarCameraSystem - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.IReferralProgramController.isEnabled (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IReferralProgramController.updateBubble (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.IReferralProgramController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.Notifiable - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.Notifiable.startNotification (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.Notifiable - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.Notifiable.addNotificators (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.Notifiable - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.Notifiable.clearNotification (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.Notifiable - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.Notifiable.stopNotification (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.Notifiable - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.Notifiable.addNotificator (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **INHERITS** -> last_stand.skeletons.ls_controller.ILSController (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.LSController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.LSController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.LSController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.LSController - **INHERITS** -> last_stand.gui.shared.utils.performance_analyzer.PerformanceAnalyzerMixin (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__timerUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__selectMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.LSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__getTimer (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.LSController.prbEntity (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__updateStates (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__closeLSViews (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__updateLastStandSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__getQueueTypeLocalizedName (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.onDisconnected (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.onLobbyInited (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__onServerSettingsChanged (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__onHangarLoadedAfterLogin (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController._LSController__onSelectVehicleInHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.LSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.LSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> adisp (Runtime module namespace reference)
- last_stand.gui.game_control.ls_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.isInited (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.version (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.ILimitedUIController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.NONE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.SHELL (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.SECRET (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.BADGE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ALL (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.REQ_CRITERIA - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.game_control.ls_controller.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_controller.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- last_stand.gui.game_control.ls_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)