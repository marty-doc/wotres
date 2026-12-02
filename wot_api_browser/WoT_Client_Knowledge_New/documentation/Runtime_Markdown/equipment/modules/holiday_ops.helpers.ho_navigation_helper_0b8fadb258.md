# holiday_ops.helpers.ho_navigation_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_navigation_helper
- **Objects:** 53
- **Updated:** 2026-12-02 11:19:43

## Objects

### holiday_ops.helpers.ho_navigation_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_navigation_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "HolidayOpsEvent", 
    "HolidayOpsNavigation", 
    "HolidayOpsNavigationHelper", 
    "IHangarSpace", 
    "LobbySimpleEvent", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "isAsync", 
    "showHolidayOpsMainView", 
    "switchHolidayOpsView"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "SWITCH_HOLIDAY_OPS_VIEW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.closeMainViewInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, isClose)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

**Additional Topics:** User Interface, Platform and System Integration

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getNavigationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.onVSEObjectChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setCurrentMenuName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HolidayOpsNavigationHelper__onSwitchEvent", 
    "clear", 
    "hangarSpace", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper._HolidayOpsNavigationHelper__onSwitchEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper"
}

### holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper"
}

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace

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

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Store and Purchases

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** File System and Packages, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Vehicles, Hangar and Garage, Python API and Object Model, XML and Game Configuration

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Hangar and Garage, Vehicles

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_navigation_helper.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Hangar and Garage

### holiday_ops.helpers.ho_navigation_helper.LobbySimpleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_navigation_helper.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### holiday_ops.helpers.ho_navigation_helper.isAsync

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_navigation_helper.showHolidayOpsMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (objectName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.helpers.ho_navigation_helper.switchHolidayOpsView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.helpers.ho_navigation_helper.HolidayOpsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.onVSEObjectChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.helpers.ho_navigation_helper.IHangarSpace - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.LobbySimpleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_navigation_helper.HolidayOpsNavigationHelper._HolidayOpsNavigationHelper__onSwitchEvent (Runtime class dictionary)
- holiday_ops.helpers.ho_navigation_helper.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)