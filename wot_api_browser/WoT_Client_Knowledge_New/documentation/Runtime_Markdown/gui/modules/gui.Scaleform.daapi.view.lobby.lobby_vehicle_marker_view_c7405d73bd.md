# gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view
- **Objects:** 82
- **Updated:** 2026-12-02 11:01:32

## Objects

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/lobby_vehicle_marker_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "IGuiLoader", 
    "IHangarSpace", 
    "LobbyVehicleMarkerView", 
    "LobbyVehicleMarkerViewMeta", 
    "Math", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "events", 
    "getVehicleClassTag", 
    "makeString", 
    "typing", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraMovementStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraRelatedEvents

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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace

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

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

**Additional Topics:** Entities and Components

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

**Additional Topics:** Camera and View

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_LobbyVehicleMarkerView__LAYERS_WITHOUT_MARKERS", 
    "_LobbyVehicleMarkerView__beginCreateVehicleMarker", 
    "_LobbyVehicleMarkerView__createPlatoonMarker", 
    "_LobbyVehicleMarkerView__createVehicleMarker", 
    "_LobbyVehicleMarkerView__destroyAllMarkers", 
    "_LobbyVehicleMarkerView__destroyMarker", 
    "_LobbyVehicleMarkerView__getCorrectedHPGuiMatrix", 
    "_LobbyVehicleMarkerView__getVehicleInfo", 
    "_LobbyVehicleMarkerView__onCameraEntityUpdated", 
    "_LobbyVehicleMarkerView__onHeroTankLoaded", 
    "_LobbyVehicleMarkerView__onSpaceDestroy", 
    "_LobbyVehicleMarkerView__onWindowStatusChanged", 
    "_LobbyVehicleMarkerView__updateAllMarkersVisibility", 
    "_LobbyVehicleMarkerView__updateMarkerVisibility", 
    "_canShowMarkers", 
    "_dispose", 
    "_onHeroPlatoonTankDestroy", 
    "_onPlatoonTankLoaded", 
    "_populate", 
    "addCgfMarker", 
    "guiLoader", 
    "hangarSpace", 
    "removeCgfMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__beginCreateVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createPlatoonMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, playerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyAllMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getCorrectedHPGuiMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onCameraEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onHeroTankLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onSpaceDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateAllMarkersVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateMarkerVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._canShowMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onHeroPlatoonTankDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onPlatoonTankLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.addCgfMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId, markerComponent, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.removeCgfMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_createCustomMarkerS", 
    "as_createMarkerS", 
    "as_createPlatoonMarkerS", 
    "as_removeMarkerS", 
    "onMarkerClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createCustomMarkerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, icon, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createMarkerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, vType, vName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createPlatoonMarkerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, vType, pName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_removeMarkerS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.onMarkerClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict"
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.getVehicleClassTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraMovementStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.CameraRelatedEvents - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createCustomMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createPlatoonMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_createMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.as_removeMarkerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerViewMeta.onMarkerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **INHERITS** -> gui.Scaleform.daapi.view.meta.LobbyVehicleMarkerViewMeta.LobbyVehicleMarkerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onHeroTankLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateAllMarkersVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getCorrectedHPGuiMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._canShowMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__createPlatoonMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onHeroPlatoonTankDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__onCameraEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__beginCreateVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__getVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__destroyAllMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._onPlatoonTankLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.removeCgfMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView._LobbyVehicleMarkerView__updateMarkerVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view.LobbyVehicleMarkerView.addCgfMarker (Runtime class dictionary)