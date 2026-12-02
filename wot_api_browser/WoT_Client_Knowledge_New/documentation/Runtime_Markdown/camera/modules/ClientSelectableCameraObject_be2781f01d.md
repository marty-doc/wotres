# ClientSelectableCameraObject

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/ClientSelectableCameraObject
- **Objects:** 99
- **Updated:** 2026-12-02 10:56:46

## Objects

### ClientSelectableCameraObject

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ClientSelectableCameraObject.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CGF", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "ClientSelectableCameraObject", 
    "ClientSelectableObject", 
    "EVENT_BUS_SCOPE", 
    "HangarCameraSystem", 
    "IHangarSpace", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.CameraMovementStates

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicle Physics and Movement

### ClientSelectableCameraObject.CameraRelatedEvents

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientSelectableCameraObject.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### ClientSelectableCameraObject.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableCameraObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_addEdgeDetect", 
    "_delEdgeDetect", 
    "_getCollisionModelsPrereqs", 
    "_getModelHeight", 
    "enabled", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "prerequisites", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "hangar_selectable_objects.interfaces.ISelectableObject"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject._addEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject._delEdgeDetect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject._getCollisionModelsPrereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject._getModelHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### ClientSelectableCameraObject.ClientSelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### ClientSelectableCameraObject.ClientSelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Controls and Input

### ClientSelectableCameraObject.ClientSelectableObject.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.ClientSelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.ClientSelectableObject"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.EVENT_BUS_SCOPE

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### ClientSelectableCameraObject.HangarCameraSystem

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Controls and Input

### ClientSelectableCameraObject.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.HangarCameraSystem"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### ClientSelectableCameraObject.IHangarSpace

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, Equipment and Consumables

### ClientSelectableCameraObject.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Client-Server Communication, Vehicle Customization

### ClientSelectableCameraObject.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Store and Purchases

### ClientSelectableCameraObject.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Store and Purchases

### ClientSelectableCameraObject.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Vehicles, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### ClientSelectableCameraObject.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### ClientSelectableCameraObject.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraObject.IHangarSpace"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Equipment and Consumables, Hangar and Garage

## Relationships

- ClientSelectableCameraObject.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.setMinDist (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.update (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.activateCamera (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.cameraExists (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.moveCamera (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.tick (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.switchToTank (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- ClientSelectableCameraObject.HangarCameraSystem - **DECLARES_METHOD** -> ClientSelectableCameraObject.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableObject - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableObject (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.setHighlight (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.prerequisites (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject._delEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.setEnable (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.onMouseDown (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject.onMouseUp (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject._getCollisionModelsPrereqs (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject._getModelHeight (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableObject._addEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableObject - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.ClientSelectableObject.enabled (Runtime property descriptor)
- ClientSelectableCameraObject.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.ClientSelectableCameraObject.state (Runtime property descriptor)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraObject.ClientSelectableCameraObject - **DECLARES_METHOD** -> ClientSelectableCameraObject.ClientSelectableCameraObject.setState (Runtime class dictionary)
- ClientSelectableCameraObject - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- ClientSelectableCameraObject.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ClientSelectableCameraObject - **IMPORTS** -> CGF (Runtime module namespace reference)
- ClientSelectableCameraObject.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraObject.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.getAnchorParams (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.isModelLoaded (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.removeVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.visibilityMask (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.space (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.init (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.refreshSpace (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.destroy (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.isPremium (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.spaceInited (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.spaceID (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.spacePath (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.spaceLoading (Runtime class dictionary)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.inited (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_PROPERTY** -> ClientSelectableCameraObject.IHangarSpace.videoCameraController (Runtime property descriptor)
- ClientSelectableCameraObject.IHangarSpace - **DECLARES_METHOD** -> ClientSelectableCameraObject.IHangarSpace.updateVehicle (Runtime class dictionary)