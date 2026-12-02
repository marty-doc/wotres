# last_stand.gui.scaleform.daapi.view.battle.markers2d.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.markers2d.manager
- **Objects:** 99
- **Updated:** 2026-12-02 11:21:19

## Objects

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "AreaMarker", 
    "AreaMarkerPlugin", 
    "Event", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "INVALID_TARGET_ID", 
    "LSAreaMarker", 
    "LSAreaMarkerPlugin", 
    "LSEquipmentsMarkerPlugin", 
    "LSMarkersManager", 
    "LSVehicleMarkerPlugin", 
    "MarkerType", 
    "MarkersManager", 
    "absolute_import", 
    "findFirst", 
    "getSwfExtensionUrl", 
    "viewitems", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBCMarkerType", 
    "getTargetID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getBCMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.INVALID_MARKER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.INVALID_MARKER_SUBTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "hasAnimation", 
    "setHasAnimation", 
    "setMarkerSubType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.hasAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setHasAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setMarkerSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_getComponent", 
    "_onReplyFeedbackReceived", 
    "_setMarkerRepliesAndCheckState", 
    "getMarkerSubtype", 
    "removeMarkerAlwaysSticky", 
    "setHasAnimation", 
    "setMarkerAlwaysSticky", 
    "setMarkerSubType", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._setMarkerRepliesAndCheckState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.removeMarkerAlwaysSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setHasAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerAlwaysSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerSubType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, subType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_EQUIPMENT_MARKER_LINKAGE", 
    "LS_MARKERS", 
    "_getMarkerLinkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin"
  ]
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin._getMarkerLinkage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin"
}

**Additional Topics:** Equipment and Consumables

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "removeAlwaysStickyMarkerId", 
    "setAlwaysStickyMarkerId", 
    "setMarkerSticky"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._updateMarkerStickyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.removeAlwaysStickyMarkerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setAlwaysStickyMarkerId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ICON_HIT_BLOCKED", 
    "IGNORE_FEEDBACKS", 
    "_LSVehicleMarkerPlugin__onVehicleBuffIconAdded", 
    "_LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged", 
    "_getActiveCommandTime", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_onClearObeliskMarker", 
    "_onVehicleFeedbackReceived", 
    "_restoreMarker", 
    "_setMarkerInitialState", 
    "fini", 
    "init", 
    "invalidateVehicleStatus", 
    "lsBattleGuiCtrl", 
    "vehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isInvulnerable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getActiveCommandTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameParts, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._hideVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onClearObeliskMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._setMarkerInitialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.vehicleStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_MarkersManager__addCanvas", 
    "_MarkersManager__createPlugins", 
    "_MarkersManager__destroyPlugins", 
    "_MarkersManager__markerWasHovered", 
    "_MarkersManager__onBattleCommunicationSettingsChanged", 
    "_MarkersManager__removeCanvas", 
    "_MarkersManager__setMarkerDuration", 
    "_MarkersManager__setPlugin", 
    "_createCanvas", 
    "_dispose", 
    "_isMarkerHoveringEnabled", 
    "_populate", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "battleCommunications", 
    "canvas", 
    "createExternalComponent", 
    "createMarker", 
    "destroyMarker", 
    "gameplayLogic", 
    "getCurrentlyAimedAtMarkerIDAndType", 
    "getPlugin", 
    "guiSessionProvider", 
    "invokeMarker", 
    "isIBCEnabled", 
    "isStickyEnabled", 
    "markerIds", 
    "onMarkerBeingHovered", 
    "setActiveCameraAimOffset", 
    "setColorBlindFlag", 
    "setColorsSchemes", 
    "setIsPivotAtCameraForMarkers", 
    "setMarkerActive", 
    "setMarkerBoundCheckEnabled", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerMinScale", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerSettings", 
    "setMarkerSticky", 
    "setScaleProps", 
    "setShowExInfoFlag", 
    "setablePluginsDict", 
    "startPlugins", 
    "stopPlugins", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__addCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionProvider, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__createPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__removeCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginName, startPlugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._createCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._isMarkerHoveringEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._updateMarkerStickyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.canvas

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isIBCEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isStickyEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.markerIds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.onMarkerBeingHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setActiveCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorBlindFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorsSchemes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSchemes, colorBlindSchemes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPivotAtCamera)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

**Additional Topics:** Battle Logic

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMinScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, inFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setScaleProps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setShowExInfoFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.stopPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.updateCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.getSwfExtensionUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extension, swf)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.canvas (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._createCanvas (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getPlugin (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.startPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.markerIds (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.vehicleStats (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onClearObeliskMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setMarkerSubType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.hasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setMarkerSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setAlwaysStickyMarkerId (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.removeAlwaysStickyMarkerId (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._updateMarkerStickyState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getBCMarkerType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getTargetID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType._member_type_ (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerSubType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._getComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._setMarkerRepliesAndCheckState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.removeMarkerAlwaysSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerAlwaysSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager - **IMPORTS** -> Event (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)