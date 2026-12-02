# grinch.gui.Scaleform.daapi.view.battle.manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.Scaleform.daapi.view.battle.manager
- **Objects:** 74
- **Updated:** 2026-12-02 11:00:16

## Objects

### grinch.gui.Scaleform.daapi.view.battle.manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AbilityEvent", 
    "CommonMarkerType", 
    "EVENT_BUS_SCOPE", 
    "GrinchMarkersManager", 
    "GrinchVehicleMarkerPlugin", 
    "MarkersManager", 
    "PLAYER_GUI_PROPS", 
    "R", 
    "RageAbilityEvent", 
    "RespawnableVehicleMarkerPlugin", 
    "TurretDeployEvent", 
    "VEHICLE_MARKER", 
    "_OWNED_BOT_NAME_FORMAT", 
    "absolute_import", 
    "backport", 
    "g_eventBus", 
    "getMasterVehicleInfo", 
    "getScoreComponent", 
    "splitVehiclePresentPoints"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.AbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DART_STUN_MARK", 
    "SONAR_MARK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.EVENT_BUS_SCOPE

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

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GrinchVehicleMarkerPlugin__onRageVehicleStatusUpdate", 
    "_GrinchVehicleMarkerPlugin__showMark", 
    "_getMarker2dType", 
    "_getMarkerSymbol", 
    "_onCrosshairShow", 
    "_onDartStunShow", 
    "_onTurretDeployUpdated", 
    "_onVehiclePointsUpdated", 
    "_setVehicleInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__onRageVehicleStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__showMark

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, methodName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarker2dType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onCrosshairShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onDartStunShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onTurretDeployUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onVehiclePointsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo, guiProps, nameParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager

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

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__addCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionProvider, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__createPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__destroyPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__markerWasHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__removeCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setMarkerDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginName, startPlugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._createCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._isMarkerHoveringEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._updateMarkerStickyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.canvas

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isIBCEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isStickyEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.markerIds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.onMarkerBeingHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setActiveCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorBlindFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorsSchemes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSchemes, colorBlindSchemes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPivotAtCamera)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerCullPlanarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

**Additional Topics:** Battle Logic

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMinScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, inFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setScaleProps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setShowExInfoFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.stopPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.updateCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.R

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

### grinch.gui.Scaleform.daapi.view.battle.manager.RageAbilityEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_restoreMarker", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### grinch.gui.Scaleform.daapi.view.battle.manager.TurretDeployEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "TURRET_DEPLOY_TIME_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.manager.VEHICLE_MARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

GrinchVehicleMarkerUI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.battle.manager.getMasterVehicleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### grinch.gui.Scaleform.daapi.view.battle.manager.getScoreComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### grinch.gui.Scaleform.daapi.view.battle.manager.splitVehiclePresentPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (presents)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- grinch.gui.Scaleform.daapi.view.battle.manager.TurretDeployEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.canvas (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._createCanvas (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.getPlugin (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.startPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_PROPERTY** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.markerIds (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.RespawnableVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__onRageVehicleStatusUpdate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onCrosshairShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onTurretDeployUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._onDartStunShow (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._GrinchVehicleMarkerPlugin__showMark (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchVehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.RageAbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.CommonMarkerType._member_type_ (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager - **DECLARES_METHOD** -> grinch.gui.Scaleform.daapi.view.battle.manager.GrinchMarkersManager._setupPlugins (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.manager.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.manager.AbilityEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)