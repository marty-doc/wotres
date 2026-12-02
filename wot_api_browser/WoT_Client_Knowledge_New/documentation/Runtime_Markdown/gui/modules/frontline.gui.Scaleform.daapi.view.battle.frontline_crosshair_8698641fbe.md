# frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair
- **Objects:** 53
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_crosshair.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AimDamagePlugin", 
    "CrosshairPanelContainer", 
    "FrontlineAimDamagePlugin", 
    "FrontlineCrosshairPanelContainer", 
    "absolute_import"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_AGGREGATION_COUNT", 
    "_AGGREGATION_DELTA", 
    "_AimDamagePlugin__collectDamageEvent", 
    "_AimDamagePlugin__damageEvents", 
    "_AimDamagePlugin__gunInstallations", 
    "_AimDamagePlugin__hasDamageReferences", 
    "_AimDamagePlugin__highDamageReference", 
    "_AimDamagePlugin__invalidateAimDamage", 
    "_AimDamagePlugin__invalidateCurrentShell", 
    "_AimDamagePlugin__invalidateCurrentVehicle", 
    "_AimDamagePlugin__invalidateDamageReferences", 
    "_AimDamagePlugin__mediumDamageReference", 
    "_AimDamagePlugin__onVehicleFeedbackReceived", 
    "_AimDamagePlugin__shellDamage", 
    "_AimDamagePlugin__updateAimDamageStage", 
    "_AimDamagePlugin__vehicleDamageRate", 
    "_DAMAGE_EVENTS", 
    "_HIGH_DAMAGE_RATE", 
    "_MEDIUM_DAMAGE_RATE", 
    "_invalidateAimDamage", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__collectDamageEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._invalidateAimDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunInstallationIndex, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "EXTERNAL_FLASH_SETTINGS", 
    "_CrosshairPanelContainer__clearGunMarkers", 
    "_CrosshairPanelContainer__configure", 
    "_CrosshairPanelContainer__exceptionalFadeIn", 
    "_CrosshairPanelContainer__handleRoleHintToggled", 
    "_CrosshairPanelContainer__setGunMarkers", 
    "_CrosshairPanelContainer__toggleFade", 
    "_addPlugins", 
    "_dispose", 
    "_getPlugins", 
    "_populate", 
    "_setSharedLayout", 
    "as_playSound", 
    "clearDistance", 
    "clearMutableDamage", 
    "createExternalComponent", 
    "createGunMarkers", 
    "getDistance", 
    "getPlugins", 
    "getScale", 
    "getViewID", 
    "getZoom", 
    "guiLoader", 
    "invalidateGunMarkers", 
    "sessionProvider", 
    "setDistance", 
    "setGunMarkerColor", 
    "setHasAmmo", 
    "setMutableDamage", 
    "setPosition", 
    "setScale", 
    "setSettings", 
    "setSize", 
    "setViewID", 
    "setZoom", 
    "startPlugins", 
    "stopPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFaded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._setSharedLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.as_playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearDistance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearMutableDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createExternalComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.invalidateGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markersInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setGunMarkerColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, color)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setHasAmmo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasAmmo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setMutableDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setViewID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.startPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.stopPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FrontlineAimDamagePlugin__onDestructibleEntityFeedbackReceived", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin._FrontlineAimDamagePlugin__onDestructibleEntityFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, _, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer._getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer"
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.AimDamagePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin._FrontlineAimDamagePlugin__onDestructibleEntityFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineAimDamagePlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.plugins.CrosshairPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__updateAimDamageStage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentShell (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__collectDamageEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateDamageReferences (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._invalidateAimDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__onVehicleFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateAimDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.AimDamagePlugin._AimDamagePlugin__invalidateCurrentVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.crosshair.container.CrosshairPanelContainer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.FrontlineCrosshairPanelContainer._getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **INHERITS** -> gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **INHERITS** -> gui.Scaleform.daapi.view.meta.CrosshairPanelContainerMeta.CrosshairPanelContainerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setViewID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._addPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getZoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getViewID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__handleRoleHintToggled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__exceptionalFadeIn (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.stopPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.invalidateGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getDistance (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__setGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._setSharedLayout (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setGunMarkerColor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setDistance (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearMutableDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setHasAmmo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._getPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setZoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__clearGunMarkers (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.as_playSound (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__configure (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setMutableDamage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.startPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.clearDistance (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer._CrosshairPanelContainer__toggleFade (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.setSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_crosshair.CrosshairPanelContainer.createExternalComponent (Runtime class dictionary)