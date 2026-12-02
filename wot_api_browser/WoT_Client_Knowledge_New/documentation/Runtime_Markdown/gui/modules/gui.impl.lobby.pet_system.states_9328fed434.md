# gui.impl.lobby.pet_system.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.states
- **Objects:** 185
- **Updated:** 2026-12-02 11:13:01

## Objects

### gui.impl.lobby.pet_system.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "CGF", 
    "CameraMover", 
    "Event", 
    "EventsHandler", 
    "HangarCameraSystem", 
    "IFadingController", 
    "IHangarSpace", 
    "IPetSystemController", 
    "LobbyStateDescription", 
    "PET_CAMERA_NAME", 
    "PetEventFullscreenWindowState", 
    "PetStorageObserver", 
    "PetStorageState", 
    "PostBattleResultsEntryState", 
    "R", 
    "SFViewLobbyState", 
    "SmoothCameraMover", 
    "StateFlags", 
    "StateIdsObserver", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroupConfigProvider", 
    "SubhangarStateGroups", 
    "TransitionType", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "WindowLayer", 
    "backport", 
    "dependency", 
    "registerStates", 
    "registerTransitions", 
    "showHangar", 
    "showPetInfoPage", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.CameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.CameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.CameraMover"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.CameraMover.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.CameraMover"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.pet_system.states.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.pet_system.states.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.pet_system.states.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.EventsHandler"
}

**Additional Topics:** Events and Handlers

### gui.impl.lobby.pet_system.states.HangarCameraSystem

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

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Controls and Input

### gui.impl.lobby.pet_system.states.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.pet_system.states.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.pet_system.states.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.states.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.states.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Vehicles

### gui.impl.lobby.pet_system.states.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.pet_system.states.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.pet_system.states.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.states.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.LobbyStateDescription"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PET_CAMERA_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Dog

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PetEventFullscreenWindowState__onSpaceChanged", 
    "_PetEventFullscreenWindowState__switchCamera", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "addNavigationTransition", 
    "fadeManager", 
    "hangarSpace", 
    "petController"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__switchCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState"
}

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_PetStorageState__hangarSpace", 
    "_PetStorageState__onSpaceChanged", 
    "_PetStorageState__petController", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "compareParams", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "goTo"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "helpers.events_handler.EventsHandler", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState._PetStorageState__onSpaceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PetStorageState.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.PetStorageState.goTo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PetStorageState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.PostBattleResultsEntryState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.SFViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SFViewLobbyState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SmoothCameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SmoothCameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SmoothCameraMover"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.StateIdsObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_stateIDs", 
    "getStateIDs", 
    "isObservingState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.StateIdsObserver.getStateIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.StateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.StateIdsObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.StateIdsObserver"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SubScopeSubLayerState"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubhangarStateGroupConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.states.SubhangarStateGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.SubhangarStateGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.SubhangarStateGroups"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.TransitionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.states.TransitionType"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.WindowLayer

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.pet_system.states.showPetInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.states.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

## Relationships

- gui.impl.lobby.pet_system.states.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.EventsHandler - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states.SubhangarStateGroupConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.CameraMover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.CameraMover - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.CameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.CameraMover - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.CameraMover.moveCameraFailed (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SmoothCameraMover - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SmoothCameraMover - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SmoothCameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState - **INHERITS** -> gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PostBattleResultsEntryState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PostBattleResultsEntryState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.pet_system.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState - **INHERITS** -> gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState.goTo (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState.compareParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState._PetStorageState__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState._onExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState._onEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageState.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__switchCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState.addNavigationTransition (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._PetEventFullscreenWindowState__onSpaceChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetEventFullscreenWindowState._onEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.tick (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageObserver - **INHERITS** -> frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.PetStorageObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageObserver.onExitState (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageObserver.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.PetStorageObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.PetStorageObserver.onEnterState (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubhangarStateGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubhangarStateGroups - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SubhangarStateGroups._member_type_ (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IFadingController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IFadingController.hide (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IFadingController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IFadingController.show (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.Event - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.Event.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SFViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.states.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.pet_system.states.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.pet_system.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.pet_system.states.StateIdsObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.StateIdsObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.StateIdsObserver.isObservingState (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.StateIdsObserver - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.StateIdsObserver.getStateIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.pet_system.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)