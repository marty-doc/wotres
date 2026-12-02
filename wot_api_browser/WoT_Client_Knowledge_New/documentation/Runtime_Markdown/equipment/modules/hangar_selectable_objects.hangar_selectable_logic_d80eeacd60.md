# hangar_selectable_objects.hangar_selectable_logic

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/hangar_selectable_objects.hangar_selectable_logic
- **Objects:** 79
- **Updated:** 2026-12-02 11:18:08

## Objects

### hangar_selectable_objects.hangar_selectable_logic

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/hangar_selectable_objects/hangar_selectable_logic.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseSelectableLogic", 
    "BigWorld", 
    "HangarSelectableLogic", 
    "IHangarSpace", 
    "ISelectableObject", 
    "SoundGroups", 
    "Waiting", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_BaseSelectableLogic__callbackRef", 
    "_callbackMethodCall", 
    "_filterEntity", 
    "_hangarSpace", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.interfaces.ISelectableLogic"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._callbackMethodCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace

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

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** File System and Packages, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Vehicles, Hangar and Garage, Python API and Object Model, XML and Game Configuration

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "enabled", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting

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

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** User Interface, Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.hangar_selectable_logic.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting"
}

**Additional Topics:** Hangar and Garage

## Relationships

- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._callbackMethodCall (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.cancelCallback (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.isOpened (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.rollback (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.show (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.isResumeLocked (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.snapshort (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.close (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.hide (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.getSuspendedWaiting (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.resume (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.isSuspended (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.isVisible (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.suspend (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaiting (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaitingView (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.Waiting._Waiting__getWaiting (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getAnchorParams (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isModelLoaded (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.removeVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.visibilityMask (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.space (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.init (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.refreshSpace (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.destroy (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isPremium (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceInited (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceID (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spacePath (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceLoading (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.inited (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.videoCameraController (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **INHERITS** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseClick (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **DECLARES_PROPERTY** -> hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.enabled (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setEnable (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject - **DECLARES_METHOD** -> hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setHighlight (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic - **IMPORTS** -> SoundGroups (Runtime module namespace reference)