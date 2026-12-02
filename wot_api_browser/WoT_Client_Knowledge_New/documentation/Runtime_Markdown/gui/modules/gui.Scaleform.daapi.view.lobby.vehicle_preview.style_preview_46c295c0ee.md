# gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview
- **Objects:** 95
- **Updated:** 2026-12-02 11:02:35

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "IHangarSpace", 
    "IHeroTankController", 
    "LobbySelectableView", 
    "PreviewSelectableLogic", 
    "R", 
    "STYLE_PREVIEW_SOUND_SPACE", 
    "ShopVehicleStylePreviewFlowLogger", 
    "ShopVehicleStylePreviewMetricsLogger", 
    "VEHPREVIEW_CONSTANTS", 
    "VIEW_ALIAS", 
    "VehicleBasePreviewMeta", 
    "VehicleStylePreview", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "getGroupFullNameResourceID", 
    "logging", 
    "text_styles", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.CameraRelatedEvents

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

**Additional Topics:** Vehicle Customization, Entities and Components

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

**Additional Topics:** Camera and View

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_activateSelectableLogic", 
    "_createSelectableLogic", 
    "_deactivateSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_highlight3DEntityAndShowTT", 
    "_populate", 
    "onFade3DEntity", 
    "onHighlight3DEntity"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "hangar_selectable_objects.interfaces.ISelectableLogicCallback"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._activateSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._deactivateSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._fade3DEntityAndHideTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._highlight3DEntityAndShowTT

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView.onFade3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView.onHighlight3DEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.PreviewSelectableLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_filterEntity"
  ], 
  "bases": [
    "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.PreviewSelectableLogic._filterEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.PreviewSelectableLogic"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.STYLE_PREVIEW_SOUND_SPACE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewFlowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewFlowLogger.logOpenPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewFlowLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_uniqueItemCode", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_hide3DSceneTooltipS", 
    "as_setAdditionalInfoS", 
    "as_setBottomPanelS", 
    "as_setDataS", 
    "as_setTopPanelS", 
    "as_show3DSceneTooltipS", 
    "onBackClick", 
    "onOpenInfoTab"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_hide3DSceneTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setAdditionalInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setBottomPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setTopPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_show3DSceneTooltipS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.onOpenInfoTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_VehicleStylePreview__handleWindowClose", 
    "_VehicleStylePreview__hangarSpace", 
    "_VehicleStylePreview__heroTanksControl", 
    "_VehicleStylePreview__onHangarCreateOrRefresh", 
    "_VehicleStylePreview__onVehicleLoading", 
    "_createSelectableLogic", 
    "_dispose", 
    "_getAdditionalInfoVO", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "closeView", 
    "onBackClick", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehicleBasePreviewMeta.VehicleBasePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._VehicleStylePreview__handleWindowClose

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._VehicleStylePreview__onHangarCreateOrRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._VehicleStylePreview__onVehicleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctxEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._createSelectableLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._getAdditionalInfoVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview.onBackClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview.setTopPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview._logger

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.g_currentPreviewVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.getGroupFullNameResourceID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewFlowLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewFlowLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setBottomPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setAdditionalInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_hide3DSceneTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_show3DSceneTooltipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleBasePreviewMeta.as_setTopPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **INHERITS** -> hangar_selectable_objects.interfaces.ISelectableLogicCallback (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView.onHighlight3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._activateSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._deactivateSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.LobbySelectableView.onFade3DEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.ShopVehicleStylePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **INHERITS** -> gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleBasePreviewMeta.VehicleBasePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._VehicleStylePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._VehicleStylePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._getAdditionalInfoVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview._VehicleStylePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.PreviewSelectableLogic - **INHERITS** -> hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.PreviewSelectableLogic - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.PreviewSelectableLogic._filterEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **EXPOSES_RUNTIME_INSTANCE** -> sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)