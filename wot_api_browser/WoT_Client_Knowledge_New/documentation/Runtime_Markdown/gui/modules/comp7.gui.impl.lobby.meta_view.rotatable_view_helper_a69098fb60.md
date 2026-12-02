# comp7.gui.impl.lobby.meta_view.rotatable_view_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.meta_view.rotatable_view_helper
- **Objects:** 96
- **Updated:** 2026-12-02 10:58:20

## Objects

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/meta_view/rotatable_view_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "CameraRelatedEvents", 
    "ClientSelectableCameraObject", 
    "Comp7Cameras", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "HangarCameraSystem", 
    "IHangarSpace", 
    "RotatableViewHelper", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.CameraRelatedEvents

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

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject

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

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Controls and Input

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DEFAULT", 
    "PRE_FLYBY", 
    "PURCHASE", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem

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

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__activateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, angle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shiftComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gameObject, prevCameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__startFlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevMatrix, targetMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.cameraExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.deactivateCameraFlyby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enableMovementByMouse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Controls and Input

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enablePlatoonMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.findCameraGameObjectByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCameraFlyBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCurrentCameraName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.moveCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onCameraAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onOrbitCameraActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.resetCameraTarget

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setDOFParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setMinDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchByCameraName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchToTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_RotatableViewHelper__hangarSpace", 
    "_RotatableViewHelper__onMouseOver3dScene", 
    "_RotatableViewHelper__onMoveSpace", 
    "getCameraEvents", 
    "getCameraManager", 
    "resetCamera", 
    "switchCamera"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMouseOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMoveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

**Additional Topics:** Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.resetCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.switchCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName, instantly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper"
}

**Additional Topics:** Camera and View, Equipment and Consumables

## Relationships

- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.switchCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMoveSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraManager (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper._RotatableViewHelper__onMouseOver3dScene (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.resetCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.RotatableViewHelper.getCameraEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.state (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.ClientSelectableCameraObject.setState (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.space (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.init (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.destroy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isPremium (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceID (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spacePath (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.inited (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Enum._convert (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.Comp7Cameras._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper - **IMPORTS** -> CGF (Runtime module namespace reference)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.setMinDist (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.update (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.activateCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.cameraExists (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.moveCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.tick (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.switchToTank (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem - **DECLARES_METHOD** -> comp7.gui.impl.lobby.meta_view.rotatable_view_helper.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)