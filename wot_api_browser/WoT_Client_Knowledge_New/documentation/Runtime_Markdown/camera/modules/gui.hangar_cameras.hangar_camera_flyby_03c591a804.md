# gui.hangar_cameras.hangar_camera_flyby

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/gui.hangar_cameras.hangar_camera_flyby
- **Objects:** 65
- **Updated:** 2026-12-02 11:05:56

## Objects

### gui.hangar_cameras.hangar_camera_flyby

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/hangar_cameras/hangar_camera_flyby.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "FlyByComponent", 
    "HangarCameraFlyby", 
    "IHangarSpace", 
    "Math", 
    "TimeDeltaMeter", 
    "_FlybyEasing", 
    "_MAX_DT", 
    "_PitchDistEasing", 
    "_YawEasing", 
    "_logger", 
    "dependency", 
    "logging", 
    "math", 
    "math_utils", 
    "registerComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.applyIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.index

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.metadata

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.ownerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.ComponentProperty"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.FlyByComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "distance", 
    "domain", 
    "duration", 
    "editorTitle", 
    "pitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HangarCameraFlyby__callback", 
    "_HangarCameraFlyby__callbackDelayer", 
    "_HangarCameraFlyby__camera", 
    "_HangarCameraFlyby__distEasing", 
    "_HangarCameraFlyby__findFlybyComponent", 
    "_HangarCameraFlyby__hangarSpace", 
    "_HangarCameraFlyby__isActive", 
    "_HangarCameraFlyby__pitchEasing", 
    "_HangarCameraFlyby__timeDeltaMeter", 
    "_HangarCameraFlyby__timeFromStart", 
    "_HangarCameraFlyby__update", 
    "_HangarCameraFlyby__yawEasing", 
    "activate", 
    "deactivate", 
    "fini", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.activate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace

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

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter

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

### gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._FlybyEasing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._FlybyEasing.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby._FlybyEasing"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._MAX_DT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.05

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_flyby._FlybyEasing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._YawEasing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_camera_flyby._FlybyEasing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._YawEasing.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.hangar_cameras.hangar_camera_flyby._YawEasing"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.hangar_cameras.hangar_camera_flyby._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Logging and Diagnostics

### gui.hangar_cameras.hangar_camera_flyby.registerComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Hangar and Garage

## Relationships

- gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing - **INHERITS** -> gui.hangar_cameras.hangar_camera_flyby._FlybyEasing (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby._PitchDistEasing.update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby._FlybyEasing - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby._FlybyEasing - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby._FlybyEasing.update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__update (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby._HangarCameraFlyby__findFlybyComponent (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.HangarCameraFlyby.isActive (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.index (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.name (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.ownerName (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.ComponentProperty - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.ComponentProperty.metadata (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby - **IMPORTS** -> math_utils (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby.FlyByComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby - **IMPORTS** -> math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.space (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isPremium (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceID (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spacePath (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.inited (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_PROPERTY** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_flyby.IHangarSpace - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_flyby - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.hangar_cameras.hangar_camera_flyby - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.hangar_cameras.hangar_camera_flyby._YawEasing - **INHERITS** -> gui.hangar_cameras.hangar_camera_flyby._FlybyEasing (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_flyby._YawEasing - **DECLARES_METHOD** -> gui.hangar_cameras.hangar_camera_flyby._YawEasing.update (Runtime class dictionary)