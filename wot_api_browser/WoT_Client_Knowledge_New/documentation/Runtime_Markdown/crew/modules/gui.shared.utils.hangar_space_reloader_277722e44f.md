# gui.shared.utils.hangar_space_reloader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.utils.hangar_space_reloader
- **Objects:** 67
- **Updated:** 2026-12-02 11:17:24

## Objects

### gui.shared.utils.hangar_space_reloader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/hangar_space_reloader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ErrorFlags", 
    "HangarSpaceReloader", 
    "IHangarSpace", 
    "IHangarSpaceReloader", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getGfImagePath", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.ErrorFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALREADY_PROCESSING_RELOAD", 
    "DUPLICATE_REQUEST", 
    "HANGAR_NOT_READY", 
    "INVALID_NAME", 
    "NONE", 
    "SPACE_PATH_NOT_INITED", 
    "WAITING_FOR_SPACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarSpaceReloader__hideWaiting", 
    "_HangarSpaceReloader__onHangarSpaceLoaded", 
    "_HangarSpaceReloader__onSpaceDestroy", 
    "buildHangarSpacePath", 
    "changeHangarSpace", 
    "destroy", 
    "hangarSpace", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.IHangarSpaceReloader"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onHangarSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.buildHangarSpacePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.changeHangarSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.hangarSpacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace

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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.shared.utils.hangar_space_reloader.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### gui.shared.utils.hangar_space_reloader.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.shared.utils.hangar_space_reloader.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, User Interface

### gui.shared.utils.hangar_space_reloader.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "changeHangarSpace", 
    "destroy", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.changeHangarSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.hangarSpacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.shared.utils.hangar_space_reloader.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.hangar_space_reloader._logger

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

### gui.shared.utils.hangar_space_reloader.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Hangar and Garage

## Relationships

- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **INHERITS** -> skeletons.gui.shared.utils.IHangarSpaceReloader (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__hideWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onSpaceDestroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.buildHangarSpacePath (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.init (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.destroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onHangarSpaceLoaded (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.hangar_space_reloader.ErrorFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.hangar_space_reloader - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.hangar_space_reloader.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.isOpened (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.rollback (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.show (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.snapshort (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.close (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.hide (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.resume (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.isVisible (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.suspend (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.init (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.destroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.space (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.init (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.isPremium (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceID (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.inited (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_PROPERTY** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace - **DECLARES_METHOD** -> gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicle (Runtime class dictionary)