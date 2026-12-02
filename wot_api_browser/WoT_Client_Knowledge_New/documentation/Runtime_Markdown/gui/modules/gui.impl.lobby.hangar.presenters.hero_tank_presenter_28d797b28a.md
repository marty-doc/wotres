# gui.impl.lobby.hangar.presenters.hero_tank_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.hero_tank_presenter
- **Objects:** 104
- **Updated:** 2026-12-02 11:12:10

## Objects

### gui.impl.lobby.hangar.presenters.hero_tank_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/hero_tank_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "HangarVehicleEvent", 
    "HeroTank", 
    "HeroTankModel", 
    "HeroTankPresenter", 
    "IHangarSpace", 
    "IItemsCache", 
    "Math", 
    "ViewComponent", 
    "WGMarkerPositionController", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.EVENT_BUS_SCOPE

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HangarVehicleEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ON_CONTEXT_MENU_CLICKED", 
    "ON_HERO_TANK_DESTROY", 
    "ON_HERO_TANK_LOADED", 
    "ON_PLATOON_TANK_DESTROY", 
    "ON_PLATOON_TANK_LOADED", 
    "PLATOON_TANK_MARKER", 
    "SELECT_VEHICLE_IN_HANGAR"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Hangar and Garage, Vehicles, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HeroTank__c11nService", 
    "_HeroTank__getVehicleDescriptorByIntCD", 
    "_HeroTank__isInPreview", 
    "_HeroTank__limitedUIController", 
    "_HeroTank__updateHeroTankVisibility", 
    "_createAppearance", 
    "_hangarSpace", 
    "_heroTankCtrl", 
    "_onVehicleDestroy", 
    "_onVehicleLoaded", 
    "_updateHeroTank", 
    "_updateInteractive", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "recreateVehicle", 
    "removeModelFromScene"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._HeroTank__getVehicleDescriptorByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._HeroTank__isInPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._HeroTank__updateHeroTankVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._createAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._onVehicleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Vehicles, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._onVehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._updateHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._updateInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Controls and Input, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.recreateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.removeModelFromScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getHeroTankMarkerType", 
    "getName", 
    "getType", 
    "heroTankMarker", 
    "setName", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.getHeroTankMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.heroTankMarker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HeroTankPresenter__clearMarkers", 
    "_HeroTankPresenter__fillHeroTank", 
    "_HeroTankPresenter__getCorrectedMarkerPosition", 
    "_HeroTankPresenter__itemsCache", 
    "_HeroTankPresenter__onCacheResync", 
    "_HeroTankPresenter__space", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__clearMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__fillHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Battle Interface and HUD, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace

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

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, Vehicles, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Entities and Components, Vehicles, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent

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

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "clear", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

add(*args, **kwargs)
Overloaded function.

1. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Vector3) -> None

2. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: Math.MatrixProvider) -> None

3. add(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel, arg1: BW::ScaleformBW::WGVehicleMarkersMatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clear(self: GUI.WGMarkerPositionController) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(self: GUI.WGMarkerPositionController, arg0: BW::WULF::PyObjectViewModel) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.hero_tank_presenter._logger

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

## Relationships

- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HangarVehicleEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__clearMarkers (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__getCorrectedMarkerPosition (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankPresenter._HeroTankPresenter__fillHeroTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **INHERITS** -> ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.onMouseClick (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.recreateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._onVehicleDestroy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.removeModelFromScene (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._HeroTank__isInPreview (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._updateInteractive (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.onEnterWorld (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._updateHeroTank (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank.onLeaveWorld (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._HeroTank__updateHeroTankVisibility (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._onVehicleLoaded (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._createAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTank._HeroTank__getVehicleDescriptorByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.heroTankMarker (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.getHeroTankMarkerType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.HeroTankModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController.remove (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.hero_tank_presenter.WGMarkerPositionController.add (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.hero_tank_presenter - **IMPORTS** -> Math (Runtime module namespace reference)