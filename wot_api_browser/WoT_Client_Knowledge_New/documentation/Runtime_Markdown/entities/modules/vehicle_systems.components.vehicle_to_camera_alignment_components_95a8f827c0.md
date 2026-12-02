# vehicle_systems.components.vehicle_to_camera_alignment_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/vehicle_systems.components.vehicle_to_camera_alignment_components
- **Objects:** 71
- **Updated:** 2026-12-02 11:23:21

## Objects

### vehicle_systems.components.vehicle_to_camera_alignment_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/vehicle_systems/components/vehicle_to_camera_alignment_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "CameraComponent", 
    "CameraRelatedEvents", 
    "DebugDrawer", 
    "IHangarSpace", 
    "IS_CLIENT", 
    "Math", 
    "TankPartIndexes", 
    "VehicleToCameraAlignmentComponent", 
    "VehicleToCameraAlignmentSystem", 
    "WeakMethodProxy", 
    "_AlignmentCameraVisuals", 
    "_DEFAULT_SCREEN_BR_CORNER", 
    "_DEFAULT_SCREEN_TL_CORNER", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "g_alignmentCameraVisuals", 
    "g_eventBus", 
    "getViewProjectionMatrix", 
    "logging", 
    "math_utils", 
    "registerComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Damage and Destruction, Equipment and Consumables

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, Events and Handlers

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fluency", 
    "name", 
    "rotationSensitivity", 
    "zoomSensitivity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.fluency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.rotationSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.zoomSensitivity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent"
}

**Additional Topics:** Aiming and Accuracy, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.CameraRelatedEvents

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

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace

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

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Damage and Destruction, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, File System and Packages, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Vehicles, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Hangar and Garage

### vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace"
}

**Additional Topics:** Camera and View, Detection and Visibility, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Camera and View, Client-Server Communication, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes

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

**Additional Topics:** Vehicles, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes"
}

**Additional Topics:** Vehicles, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Reactions", 
    "Veh2CamAlignmentActivate", 
    "Veh2CamAlignmentIterate", 
    "_VehicleToCameraAlignmentSystem__alignCenters", 
    "_VehicleToCameraAlignmentSystem__getHangarVehicleCenter", 
    "_VehicleToCameraAlignmentSystem__handleResize", 
    "_VehicleToCameraAlignmentSystem__onCameraSwitched", 
    "_VehicleToCameraAlignmentSystem__projectViewportToWorld", 
    "_VehicleToCameraAlignmentSystem__waitAABBLoaded", 
    "_hangarSpace", 
    "alignCamera", 
    "getTargetPosition", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Hangar and Garage, Camera and View, Equipment and Consumables, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Events and Handlers, User Interface

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewportPoint, depth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.alignCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cameraName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.getTargetPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "draw", 
    "toggle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.draw

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aabbCenter, vehicleSize, frameCenter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Logging and Diagnostics

### vehicle_systems.components.vehicle_to_camera_alignment_components.g_alignmentCameraVisuals

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "enabled", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals"
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.getViewProjectionMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Camera and View, Equipment and Consumables, Platform and System Integration

### vehicle_systems.components.vehicle_to_camera_alignment_components.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.draw (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals.toggle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getAnchorParams (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isModelLoaded (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.removeVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.visibilityMask (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.space (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.init (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.refreshSpace (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.destroy (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isPremium (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceInited (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceID (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spacePath (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.spaceLoading (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.inited (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.videoCameraController (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.IHangarSpace.updateVehicle (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.name (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.fluency (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.rotationSensitivity (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent - **DECLARES_PROPERTY** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CameraComponent.zoomSensitivity (Runtime property descriptor)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.destroy (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> DebugDrawer (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **EXPOSES_RUNTIME_INSTANCE** -> vehicle_systems.components.vehicle_to_camera_alignment_components._AlignmentCameraVisuals (Instance found in module global namespace)
- vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.TankPartIndexes.getName (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> Math (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> logging (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__alignCenters (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__waitAABBLoaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__onCameraSwitched (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__projectViewportToWorld (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__getHangarVehicleCenter (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingLoaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem._VehicleToCameraAlignmentSystem__handleResize (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.tick (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.onMappingUnloaded (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.alignCamera (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem - **DECLARES_METHOD** -> vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentSystem.getTargetPosition (Runtime class dictionary)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> math_utils (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- vehicle_systems.components.vehicle_to_camera_alignment_components.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.VehicleToCameraAlignmentComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_to_camera_alignment_components.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)