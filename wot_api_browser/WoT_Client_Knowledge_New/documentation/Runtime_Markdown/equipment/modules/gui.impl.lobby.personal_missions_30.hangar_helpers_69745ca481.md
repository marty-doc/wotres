# gui.impl.lobby.personal_missions_30.hangar_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.personal_missions_30.hangar_helpers
- **Objects:** 175
- **Updated:** 2026-12-02 11:12:53

## Objects

### gui.impl.lobby.personal_missions_30.hangar_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_missions_30/hangar_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "AssemblingManager", 
    "CGF", 
    "CameraNameTemplates", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HangarCameraSystem", 
    "HangarOperationsSystem", 
    "IHangarSpace", 
    "STAGES_CONFIG", 
    "Sequence", 
    "SoundGroups", 
    "SoundsKeys", 
    "SoundsStateKeys", 
    "StageAdditions", 
    "StageInfo", 
    "TYPE_CHECKING", 
    "TopCameras", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "nextTick", 
    "partial", 
    "showPM30OperationAssemblingVideoWindow"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "_AssemblingManager__activateAddition", 
    "_AssemblingManager__activateStage", 
    "_AssemblingManager__activateStageFade", 
    "_AssemblingManager__activateStages", 
    "_AssemblingManager__activateVehicleGO", 
    "_AssemblingManager__deactivateAddition", 
    "_AssemblingManager__deactivateStage", 
    "_AssemblingManager__deactivateStageFade", 
    "_AssemblingManager__getStage", 
    "_AssemblingManager__getStageAddition", 
    "_AssemblingManager__getVehicleGOForOperation", 
    "_AssemblingManager__notifyCursorOver3DScene", 
    "_AssemblingManager__onAnimationFinished", 
    "_AssemblingManager__onCameraSwitched", 
    "_AssemblingManager__onMouseOver3dScene", 
    "_AssemblingManager__onMoveSpace", 
    "_AssemblingManager__onVideoFinished", 
    "_AssemblingManager__setAndActivateVehicleGO", 
    "_AssemblingManager__switchByCameraName", 
    "activateSelectableLogic", 
    "assembleObtainedStages", 
    "assembleStage", 
    "changeVehicleGO", 
    "deactivate", 
    "deactivateSelectableLogic", 
    "deactivateVehicleGO", 
    "destroy", 
    "getCameraEvents", 
    "getCameraManager", 
    "getHangarOperationsManager", 
    "hangarSpace", 
    "init", 
    "inited", 
    "isRewardAssemblingInProgress", 
    "isSwitchingToFreeFarCameraNeeded", 
    "isSwitchingToTopCameraNeeded", 
    "isVehicleGOForOperationReady", 
    "onFocus", 
    "setHangarProgressionStateOff", 
    "setHangarProgressionStateOn", 
    "setRewardAssemblingInProgress", 
    "startTopCameraAnimation", 
    "switchCameraToFreeFarPosition", 
    "switchCameraToFreePosition", 
    "switchCameraToMainPosition", 
    "switchCameraToStagePosition", 
    "switchCameraToTopPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateAddition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStageFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageFade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateAddition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stageNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStageFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStageAddition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, additionKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getVehicleGOForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__notifyCursorOver3DScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onAnimationFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Animation, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMouseOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Controls and Input, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onVideoFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__setAndActivateVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleGOForOperation, vehicleStagesComponent, operationID, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.activateSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleObtainedStages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleStage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.changeVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID, currentStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateVehicleGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getHangarOperationsManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isRewardAssemblingInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToFreeFarCameraNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToTopCameraNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isVehicleGOForOperationReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setRewardAssemblingInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Progression and Economy

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.startTopCameraAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Animation, Camera and View, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreeFarPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreePosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToMainPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToStagePosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToTopPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FREE", 
    "FREE_FAR", 
    "STAGE", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.CameraRelatedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Camera and View, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem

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

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Entities and Components, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** User Interface, Camera and View, Events and Handlers, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Controls and Input

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "HangarOperationActivated", 
    "HangarOperationDeactivated", 
    "HangarOperationIterate", 
    "MissionSelectionActivated", 
    "MissionSelectionDeactivated", 
    "Reactions", 
    "StagesAccess", 
    "addTimer", 
    "getStagesForOperation", 
    "getVehicleForOperation", 
    "onHangarOperationAdded", 
    "onHangarOperationRemoved", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onVehicleClickAction", 
    "setStagesForOperation", 
    "setVehicleGOForOperation", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.addTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timerName, duration, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getStagesForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getVehicleForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hangarOperationsComponent, stagesAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stagesAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onVehicleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setStagesForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stagesAccess, operationID, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setVehicleGOForOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID, vehicleGO)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, User Interface

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Store and Purchases

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicles

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.State

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Stopped

  Paused

  Running

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addPauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.getDurationByLayerName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.layerNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.pause

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pause(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removePauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Missions and Objectives, Client-Server Communication, Entities and Components

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChangeByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Missions and Objectives, Client-Server Communication, Entities and Components

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestTime(self: GenericComponents.Sequence, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Missions and Objectives, Client-Server Communication, Entities and Components

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.speed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Vehicle Physics and Movement

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.syncSubSequences

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

syncSubSequences(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Hangar and Garage

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.transition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAMPAIGNS_1_2_AMBIENT", 
    "CAMPAIGNS_1_2_EXIT", 
    "CAMPAIGNS_1_2_MUSIC", 
    "CAMPAIGN_3_ENTER", 
    "CAMPAIGN_3_EXIT", 
    "CAMPAIGN_SELECTOR_ENTER", 
    "CAMPAIGN_SELECTOR_EXIT", 
    "FROM_ASSEMBLING", 
    "PLAY_ANIMATION_EVENT", 
    "SWITCH_CAMERA_EVENT", 
    "TO_ASSEMBLING", 
    "VEHICLE_CLICK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsStateKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CAMPAIGNS_1_2_STATE", 
    "CAMPAIGN_3_STATE", 
    "CAMPAIGN_SELECTOR_STATE", 
    "HANGAR_PLACE_PERSONAL_MISSIONS_STATE", 
    "HANGAR_PLACE_STATE", 
    "HANGAR_PROGRESSION_OFF_STATE", 
    "HANGAR_PROGRESSION_ON_STATE", 
    "HANGAR_PROGRESSION_STATE", 
    "PERSONAL_MISSIONS_STATE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CAPE", 
    "SUPPORT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_StageInfo__assemblingType", 
    "_StageInfo__getAssemblingType", 
    "_StageInfo__getVideoPath", 
    "additions", 
    "assemblingType", 
    "operationId", 
    "stageId", 
    "stages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getAssemblingType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getVideoPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo"
}

**Additional Topics:** File System and Packages, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo.assemblingType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras._member_type_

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
  "owner_class": "gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras"
}

**Additional Topics:** Camera and View, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.personal_missions_30.hangar_helpers._logger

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

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Timers and Scheduling

### gui.impl.lobby.personal_missions_30.hangar_helpers.partial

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

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.personal_missions_30.hangar_helpers.showPM30OperationAssemblingVideoWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

## Relationships

- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getAssemblingType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo._StageInfo__getVideoPath (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.StageInfo.assemblingType (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.StageAdditions._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.CameraNameTemplates._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsStateKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.TopCameras._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.tick (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onVehicleClickAction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getVehicleForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionAdded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onHangarOperationRemoved (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setVehicleGOForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.tick (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.onSelectionRemoved (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.setStagesForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.addTimer (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.HangarOperationsSystem.getStagesForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerName (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.syncSubSequences (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStopReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.stop (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.layerNames (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.State (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.pause (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChangeByName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.duration (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.speed (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestTime (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addPauseReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removePauseReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.transition (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.state (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.start (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.addStartReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStartReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.time (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.requestLayerChange (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.removeStopReaction (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.activeLayerIdx (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.Sequence.getDurationByLayerName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.SoundsKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreeFarPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.startTopCameraAnimation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMoveSpace (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getVehicleGOForOperation (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onMouseOver3dScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStageAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.onFocus (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToMainPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToFreePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivate (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__deactivateAddition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToTopCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.changeVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOff (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.destroy (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToTopPosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isVehicleGOForOperationReady (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__switchByCameraName (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleObtainedStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__setAndActivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getHangarOperationsManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.activateSelectableLogic (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStageFade (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraEvents (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__getStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.switchCameraToStagePosition (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.deactivateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onAnimationFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setRewardAssemblingInProgress (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onVideoFinished (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.assembleStage (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__notifyCursorOver3DScene (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.getCameraManager (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__onCameraSwitched (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateStages (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.inited (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager._AssemblingManager__activateVehicleGO (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.setHangarProgressionStateOn (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager - **DECLARES_METHOD** -> gui.impl.lobby.personal_missions_30.hangar_helpers.AssemblingManager.isSwitchingToFreeFarCameraNeeded (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.hangar_helpers.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.hangar_helpers - **IMPORTS** -> Event (Runtime module namespace reference)