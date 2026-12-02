# gui.Scaleform.daapi.view.battle.shared.markers2d

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d
- **Objects:** 48
- **Updated:** 2026-12-02 11:00:48

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "KillCamMarkersManager", 
    "MarkersManager", 
    "absolute_import", 
    "manager", 
    "markers", 
    "plugins", 
    "settings", 
    "timer", 
    "vehicle_plugins"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.KillCamMarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.KillCamMarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.KillCamMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__addCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionProvider, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__createPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__destroyPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__markerWasHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__removeCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__setMarkerDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__setPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginName, startPlugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._createCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._isMarkerHoveringEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._updateMarkerStickyState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.canvas

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.isIBCEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.isStickyEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.markerIds

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.onMarkerBeingHovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHovered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setActiveCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setColorBlindFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setColorsSchemes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultSchemes, colorBlindSchemes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setIsPivotAtCameraForMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPivotAtCamera)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerCullPlanarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerMinScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, inFocus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setScaleProps

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setShowExInfoFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.stopPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.updateCameraAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager"
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setScaleProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.canvas (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._createCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.stopPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.isStickyEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setColorsSchemes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.startPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.isIBCEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.markerIds (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager.createExternalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.KillCamMarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.KillCamMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.KillCamMarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.timer (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins (Runtime module namespace reference)