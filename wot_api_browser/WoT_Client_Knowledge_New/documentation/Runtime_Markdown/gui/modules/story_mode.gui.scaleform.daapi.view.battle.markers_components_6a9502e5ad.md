# story_mode.gui.scaleform.daapi.view.battle.markers_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.scaleform.daapi.view.battle.markers_components
- **Objects:** 141
- **Updated:** 2026-12-02 11:23:00

## Objects

### story_mode.gui.scaleform.daapi.view.battle.markers_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AbilityFullScreenMapComponent", 
    "AbilityLocationMarkerComponent", 
    "AbilityMinimapComponent", 
    "AbilityReconFullscreenMapComponent", 
    "AbilityReconMinimapComponent", 
    "BaseMinimapMarkerComponent", 
    "BigWorld", 
    "CIRCLE_STYLE", 
    "CONTAINER_NAME", 
    "ComponentBitMask", 
    "ENTRY_SYMBOL_NAME", 
    "IBattleSessionProvider", 
    "INVALID_TARGET_ID", 
    "LootFullScreenMapComponent", 
    "LootMarkerComponent", 
    "LootMinimapComponent", 
    "MarkerType", 
    "Math", 
    "PolygonalZoneFullScreenMapMarkerComponent", 
    "PolygonalZoneMinimapMarkerComponent", 
    "R", 
    "RECON_ABILITY", 
    "SMBitmapComponent", 
    "SMFullScreenMapBitmapComponent", 
    "SMPolygonalZoneMinimapMarkerComponent", 
    "SoundGroups", 
    "StoryModeLootableComponent", 
    "TYPE_CHECKING", 
    "VDAY_LOOT_CAPTURE_COMPLETE_SOUND", 
    "VDAY_LOOT_CAPTURE_PROGRESS_SOUND", 
    "VDAY_LOOT_CAPTURE_RTPC", 
    "VDAY_LOOT_CAPTURE_START_SOUND", 
    "VDAY_LOOT_CAPTURE_STOP_SOUND", 
    "VIEW_RANGE_CIRCLES_AS3_DESCR", 
    "WWISE", 
    "World2DLocationMarkerComponent", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "minimap_utils", 
    "round_py2_style", 
    "time_utils"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupMarker", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MINIMAP_SIZE", 
    "_applyScale", 
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent._applyScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_addRangeCircle", 
    "_applyScale", 
    "_createMarker", 
    "_deleteMarker", 
    "_removeRangeCircle", 
    "_sessionProvider"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._addRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, viewRangeRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._applyScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._removeRangeCircle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_createMarker", 
    "_deleteMarker", 
    "_getPlugin", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.attachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guiProvider, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALPHA", 
    "COLOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE.COLOR

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.CONTAINER_NAME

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.ComponentBitMask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANIM_SEQUENCE_MARKER", 
    "DIRECTION_INDICATOR", 
    "FULLSCREEN_MAP_MARKER", 
    "LIST", 
    "MARKER_2D", 
    "MINIMAP_MARKER", 
    "NONE", 
    "TERRAIN_MARKER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.ENTRY_SYMBOL_NAME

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cancelTimer", 
    "_onStartCapturing", 
    "_onStopCapturing", 
    "_setupMarker", 
    "_tick", 
    "bcMarkerType", 
    "clear", 
    "configReader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._cancelTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStartCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startTime, captureTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStopCapturing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setupMarker", 
    "configReader", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PolygonalZoneMinimapMarkerComponent__getMarkerProperties", 
    "_PolygonalZoneMinimapMarkerComponent__isColorBlind", 
    "_PolygonalZoneMinimapMarkerComponent__onSettingsChanged", 
    "_addMask", 
    "_fillMaskingPolygons", 
    "_getGradientSize", 
    "_getSize", 
    "_initPolygon", 
    "_setupMarker", 
    "_updateMasks", 
    "_updatePolygon", 
    "configReader", 
    "detachGUI", 
    "getPolygon", 
    "isVisible", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isColorBlind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._addMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mask, xc, yc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.R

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.RECON_ABILITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smn_recon_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_setupMarker", 
    "configReader", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent.maskType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent._getSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PREFAB_URL_BY_STYLE", 
    "_loadPrefab", 
    "_onPrefabLoaded", 
    "onDestroy", 
    "set_startTime"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._loadPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.set_startTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prevValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_COMPLETE_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_complete

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_PROGRESS_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_progress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_RTPC

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

RTPC_ext_vday_capture_progress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_START_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_start

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_STOP_SOUND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

sm_gp_vday_zone_interest_capture_stop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VIEW_RANGE_CIRCLES_AS3_DESCR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AS_ADD_DYN_CIRCLE", 
    "AS_ADD_MAX_DRAW_CIRCLE", 
    "AS_ADD_MAX_VIEW_CIRCLE", 
    "AS_ADD_MIN_SPOTTING_CIRCLE", 
    "AS_DEL_DYN_CIRCLE", 
    "AS_DEL_MAX_DRAW_CIRCLE", 
    "AS_DEL_MAX_VIEW_CIRCLE", 
    "AS_DEL_MIN_SPOTTING_CIRCLE", 
    "AS_INIT_ARENA_SIZE", 
    "AS_REMOVE_ALL_CIRCLES", 
    "AS_UPDATE_DYN_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BOOST_START", 
    "BOUNDS", 
    "BOUNDS_MIN_SCALE", 
    "CULL_DISTANCE", 
    "DISTANCE_FOR_MIN_Y_OFFSET", 
    "INNER_BOUNDS", 
    "MAX_Y_BOOST", 
    "MAX_Y_OFFSET", 
    "MIN_SCALE", 
    "MIN_Y_OFFSET", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._setupMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gui, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.bcMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.configReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.guiMarkerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.symbol

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent - **INHERITS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._onPrefabLoaded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.onDestroy (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._loadPrefab (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.set_startTime (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent - **INHERITS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.ComponentBitMask - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> WWISE (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._addMask (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.symbol (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._onSettingsChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.guiMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent - **INHERITS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._createMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._deleteMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._removeRangeCircle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._applyScale (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._addRangeCircle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent - **INHERITS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE.COLOR (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.ENTRY_SYMBOL_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.clear (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._tick (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._cancelTimer (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStopCapturing (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStartCapturing (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.bcMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent - **INHERITS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent - **INHERITS** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent._applyScale (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> Math (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.VIEW_RANGE_CIRCLES_AS3_DESCR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.CONTAINER_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType._member_type_ (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._createMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._deleteMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.clear (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._getPlugin (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_PROPERTY** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.attachGUI (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent - **DECLARES_METHOD** -> story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setVisible (Runtime class dictionary)