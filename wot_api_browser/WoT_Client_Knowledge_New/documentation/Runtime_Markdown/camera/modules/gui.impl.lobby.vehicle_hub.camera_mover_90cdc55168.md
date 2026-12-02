# gui.impl.lobby.vehicle_hub.camera_mover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.camera_mover
- **Objects:** 46
- **Updated:** 2026-12-02 11:14:05

## Objects

### gui.impl.lobby.vehicle_hub.camera_mover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/camera_mover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CGF", 
    "CameraMover", 
    "IHangarSpace", 
    "OrbitComponent", 
    "VehicleHubCameraMover", 
    "absolute_import", 
    "dependency", 
    "math", 
    "reduceToPI"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.CameraMover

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.CameraMover"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCameraFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.CameraMover"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "currentDist", 
    "currentPitch", 
    "currentYaw", 
    "distLimits", 
    "pitchLimits", 
    "yawLimits"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentDist

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.distLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.pitchLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.yawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleHubCameraMover__hangarSpace", 
    "moveCamera"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover.moveCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraManager, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.vehicle_hub.camera_mover.reduceToPI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inAngle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentYaw (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentPitch (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.currentDist (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.distLimits (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.yawLimits (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.OrbitComponent.pitchLimits (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.camera_mover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover - **INHERITS** -> gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.VehicleHubCameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.CameraMover - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.camera_mover.CameraMover - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCamera (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover.CameraMover - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.camera_mover.CameraMover.moveCameraFailed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.camera_mover - **IMPORTS** -> math (Runtime module namespace reference)