# gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller
- **Objects:** 73
- **Updated:** 2026-12-02 11:00:44

## Objects

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AreaMarker", 
    "BaseMarkerController", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IArenaVehiclesController", 
    "INVALID_TARGET_ID", 
    "MarkerGUIProvider", 
    "MarkerParamsFactory", 
    "TimeInterval", 
    "_logger", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "listvalues", 
    "logging", 
    "partial", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "areaRadius", 
    "disappearingRadius", 
    "getDistanceToArea", 
    "reverseDisappearing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.areaRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.disappearingRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.getDistanceToArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observableVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.reverseDisappearing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_UPDATE_TICK_LENGTH", 
    "_attachGUIToMarkers", 
    "_checkGlobalVisibilityForMarker", 
    "_checkInitedPlugin", 
    "_clear", 
    "_handleGUIVisibility", 
    "_tickUpdate", 
    "addMarker", 
    "allMarkers", 
    "allMarkersID", 
    "checkStartTimer", 
    "checkStopTimer", 
    "createMarker", 
    "getMarkerById", 
    "getPluginID", 
    "hideMarkers", 
    "hideMarkersById", 
    "init", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "removeMarker", 
    "setMarkerMatrix", 
    "showMarkers", 
    "showMarkersById", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._attachGUIToMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkGlobalVisibilityForMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkInitedPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._tickUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.addMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkersID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStartTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStopTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getMarkerById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getPluginID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkersById

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.isMarkerActuallyVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeAllMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkersById

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_MarkerGUIProvider__onComponentRegistered", 
    "_MarkerGUIProvider__onComponentUnregistered", 
    "clear", 
    "getFullscreenMapPlugin", 
    "getMarkers2DPlugin", 
    "getMinimapPlugin", 
    "getVehicleMarkerPlugin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentRegistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentUnregistered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getFullscreenMapPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMarkers2DPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMinimapPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getVehicleMarkerPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MARKER_DATA", 
    "_readComponent", 
    "_readComponents", 
    "_readParams", 
    "buildBitMask", 
    "getMarkerParams", 
    "readConfigs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section, componentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, config, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.buildBitMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.getMarkerParams

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.readConfigs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval._TimeInterval__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.isStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller._logger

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getFullscreenMapPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getVehicleMarkerPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMinimapPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMarkers2DPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentUnregistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.buildBitMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.readConfigs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.getMarkerParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._attachGUIToMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._tickUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStopTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkersById (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getMarkerById (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getPluginID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStartTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeAllMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.addMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkersID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.isMarkerActuallyVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkGlobalVisibilityForMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkInitedPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._handleGUIVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkersById (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.disappearingRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.areaRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.reverseDisappearing (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.getDistanceToArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)