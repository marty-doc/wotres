# gui.impl.lobby.hangar.presenters.vehicle_menu_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_menu_presenter
- **Objects:** 95
- **Updated:** 2026-12-02 11:12:20

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "HangarVideoCameraController", 
    "IHangarGuiController", 
    "IHangarSpace", 
    "IPrbListener", 
    "VehicleMenuModel", 
    "VehicleMenuPresenter", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HangarVideoCameraController__disableVideoCamera", 
    "_HangarVideoCameraController__enableVideoCamera", 
    "_HangarVideoCameraController__setEnabled", 
    "appLoader", 
    "destroy", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "hangarSpace", 
    "init", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController._HangarVideoCameraController__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.startPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.stopPrbListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel.getMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel.getMenuEntriesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel.setMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleMenuPresenter__hangarGuiCtrl", 
    "_VehicleMenuPresenter__hangarSpace", 
    "_VehicleMenuPresenter__initMenuEntries", 
    "_VehicleMenuPresenter__onNavigate", 
    "_VehicleMenuPresenter__onVehicleChanged", 
    "_VehicleMenuPresenter__onVehicleChanging", 
    "_VehicleMenuPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "cameraController", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter.cameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.prbEntity (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.handleKeyEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.handleMouseEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController._HangarVideoCameraController__setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.HangarVideoCameraController.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter.cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__onVehicleChanging (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.VehicleMenuPresenter._VehicleMenuPresenter__initMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_menu_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)