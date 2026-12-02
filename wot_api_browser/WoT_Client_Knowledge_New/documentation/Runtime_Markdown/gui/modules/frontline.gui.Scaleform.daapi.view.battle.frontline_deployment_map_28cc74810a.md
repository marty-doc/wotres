# frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map
- **Objects:** 100
- **Updated:** 2026-12-02 10:59:02

## Objects

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_deployment_map.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "DeploymentHeadquartersStatusEntriesPlugin", 
    "DeploymentSectorBaseEntriesPlugin", 
    "DevelopmentRespawnEntriesPlugin", 
    "EpicGlobalSettingsPlugin", 
    "EpicMinimapPingPlugin", 
    "FrontlineDeploymentMapComponent", 
    "FrontlineDeploymentMapMeta", 
    "GUI", 
    "HeadquartersStatusEntriesPlugin", 
    "LAYER_NAMES", 
    "MINIMAP_SCALE_TYPES", 
    "ProtectionZoneEntriesPlugin", 
    "RecoveringVehiclesPlugin", 
    "RespawningPersonalEntriesPlugin", 
    "SectorBaseEntriesPlugin", 
    "SectorOverlayEntriesPlugin", 
    "SectorStatusEntriesPlugin", 
    "StepRepairPointEntriesPlugin", 
    "_C_NAME", 
    "_DEPLOY_MAP_PATH", 
    "_FRONT_LINE_DEV_VISUALIZATION_SUPPORTED", 
    "_IMAGE_PATH_FORMATTER", 
    "_S_NAME", 
    "absolute_import", 
    "minimap_utils", 
    "settings"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentHeadquartersStatusEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.HeadquartersStatusEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentSectorBaseEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorBaseEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_DevelopmentRespawnEntriesPlugin__addRPEntry", 
    "_DevelopmentRespawnEntriesPlugin__markers", 
    "_DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, frontlinePoints, attackerIntruder, defenderIntruder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_toogleVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin._toogleVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EpicMinimapPingPlugin__getNearestBaseForPosition", 
    "_EpicMinimapPingPlugin__getNearestHQForPosition", 
    "_EpicMinimapPingPlugin__make3DPingHQ", 
    "_EpicMinimapPingPlugin__onSectorBaseAdded", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_onPlayerMissionUpdated", 
    "_processCommandByPosition", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickPos, range_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clickPos, range_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, bases)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getClickPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getIdByBaseNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._onPlayerMissionUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._processCommandByPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_createFlashComponent", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "canChangeAlpha", 
    "changeMinimapZoom", 
    "getRangeScale", 
    "getVisualBounds", 
    "onZoomModeChanged", 
    "setEntryParameters", 
    "setMinimapCenterEntry", 
    "updateSectorStates"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._createFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getFlashName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._processMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.canChangeAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.changeMinimapZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getRangeScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getVisualBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.onZoomModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, change)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setEntryParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setMinimapCenterEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.updateSectorStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setMapDimensionsS"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta.as_setMapDimensionsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, widthPx, heightPx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HeadquartersStatusEntriesPlugin__addHQEntry", 
    "_HeadquartersStatusEntriesPlugin__hasActiveCommit", 
    "_HeadquartersStatusEntriesPlugin__hqsDict", 
    "_HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged", 
    "_HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__onRemoveCommandReceived", 
    "_HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__symbolAlly", 
    "_HeadquartersStatusEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, hqId, duration, cmdName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, entityID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.LAYER_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.MINIMAP_SCALE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ProtectionZoneEntriesPlugin__addProtectionZoneEntry", 
    "_ProtectionZoneEntriesPlugin__onProtZoneAdded", 
    "_ProtectionZoneEntriesPlugin__personalTeam", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, protZone, center, bounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RecoveringVehiclesPlugin__arena_onVehicleRecovered", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin"
}

**Additional Topics:** Battle Logic

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "RESPAWN_MODES", 
    "_RespawningPersonalEntriesPlugin__lastCtrlMode", 
    "_enableCameraEntryInCtrlMode", 
    "_invalidateMarkup", 
    "_updateCirlcesState", 
    "initControlMode", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._invalidateMarkup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._updateCirlcesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_SectorBaseEntriesPlugin__addPointEntry", 
    "_SectorBaseEntriesPlugin__hasActiveCommit", 
    "_SectorBaseEntriesPlugin__markerIDs", 
    "_SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived", 
    "_SectorBaseEntriesPlugin__onRemoveCommandReceived", 
    "_SectorBaseEntriesPlugin__onReplyFeedbackReceived", 
    "_SectorBaseEntriesPlugin__onSectorBaseAdded", 
    "_SectorBaseEntriesPlugin__onSectorBaseCaptured", 
    "_SectorBaseEntriesPlugin__onSectorBasePointsUpdate", 
    "_SectorBaseEntriesPlugin__personalTeam", 
    "_SectorBaseEntriesPlugin__symbolAlly", 
    "_SectorBaseEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID, commandID, markerType, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorBase)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_SectorOverlayEntriesPlugin__onOverlayTriggered", 
    "_SectorOverlayEntriesPlugin__onRespawnVisibility", 
    "_onPlayerSectorGroupChanged", 
    "fini", 
    "start"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorStatusEntriesPlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SectorStatusEntriesPlugin__addZoneEntry", 
    "_SectorStatusEntriesPlugin__onSectorGroupUpdated", 
    "_SectorStatusEntriesPlugin__personalTeam", 
    "_onPlayerSectorGroupChanged", 
    "_posDict", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupId, state, center, bounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_StepRepairPointEntriesPlugin__addRPEntry", 
    "_StepRepairPointEntriesPlugin__onCircleStatusChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointAdded", 
    "_StepRepairPointEntriesPlugin__ptDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, symbol, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type_, pointId, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointId, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepRepairPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._C_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._DEPLOY_MAP_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_level0.root.view.main.epicDeploymentMap.mapContainer.entriesContainer

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._FRONT_LINE_DEV_VISUALIZATION_SUPPORTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._IMAGE_PATH_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img://{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._S_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorStatusEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._S_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentSectorBaseEntriesPlugin - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.SectorBaseEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineMinimapMeta.FrontlineMinimapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DeploymentHeadquartersStatusEntriesPlugin - **INHERITS** -> frontline.gui.Scaleform.daapi.view.battle.frontline_minimap.HeadquartersStatusEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.MINIMAP_SCALE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map._C_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.LAYER_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **INHERITS** -> frontline.gui.Scaleform.daapi.view.meta.FrontlineDeploymentMapMeta.FrontlineDeploymentMapMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.updateSectorStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._setupPlugins (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setEntryParameters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getVisualBounds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._createFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getMinimapTexture (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.canChangeAlpha (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._getFlashName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.getRangeScale (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.setMinimapCenterEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.onZoomModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent.changeMinimapZoom (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.FrontlineDeploymentMapComponent._processMinimapSize (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.EpicGlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map - **IMPORTS** -> GUI (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateSettings (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._updateCirlcesState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin._invalidateMarkup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RespawningPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin - **DECLARES_METHOD** -> frontline.gui.Scaleform.daapi.view.battle.frontline_deployment_map.RecoveringVehiclesPlugin.stop (Runtime class dictionary)