# hangar_selectable_objects.base_selectable_logic

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/hangar_selectable_objects.base_selectable_logic
- **Objects:** 56
- **Updated:** 2026-12-02 11:18:08

## Objects

### hangar_selectable_objects.base_selectable_logic

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/hangar_selectable_objects/base_selectable_logic.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseSelectableLogic", 
    "IHangarSpace", 
    "ISelectableLogic", 
    "ISelectableLogicCallback", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "weakref"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic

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

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._callbackMethodCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, methodName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace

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

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** File System and Packages, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Vehicles, Hangar and Garage, Python API and Object Model, XML and Game Configuration

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage, Controls and Input

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onNotifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCursorOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Events and Handlers, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

**Additional Topics:** Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onFade3DEntity", 
    "onHighlight3DEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Hangar and Garage

### hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback"
}

**Additional Topics:** BigWorld Engine, Client-Server Communication, Entities and Components, Events and Handlers

### hangar_selectable_objects.base_selectable_logic._logger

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

**Additional Topics:** Hangar and Garage, Logging and Diagnostics

## Relationships

- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._callbackMethodCall (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic - **IMPORTS** -> logging (Runtime module namespace reference)
- hangar_selectable_objects.base_selectable_logic - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic - **IMPORTS** -> weakref (Runtime module namespace reference)
- hangar_selectable_objects.base_selectable_logic - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onHighlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onFade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.getAnchorParams (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.isModelLoaded (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.removeVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.visibilityMask (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.space (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.init (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.refreshSpace (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.destroy (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.isPremium (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceInited (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceID (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.spacePath (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceLoading (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.inited (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_PROPERTY** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.videoCameraController (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace - **DECLARES_METHOD** -> hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicle (Runtime class dictionary)