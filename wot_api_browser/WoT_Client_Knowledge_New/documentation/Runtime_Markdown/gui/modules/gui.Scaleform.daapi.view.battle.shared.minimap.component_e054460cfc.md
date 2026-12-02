# gui.Scaleform.daapi.view.battle.shared.minimap.component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.minimap.component
- **Objects:** 119
- **Updated:** 2026-12-02 11:00:50

## Objects

### gui.Scaleform.daapi.view.battle.shared.minimap.component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "GUI", 
    "IBattleSessionProvider", 
    "IMinimapComponent", 
    "InputKeyMode", 
    "MapZonesEntriesPlugin", 
    "Math", 
    "MinimapComponent", 
    "MinimapMeta", 
    "MinimapPluginsCollection", 
    "SoundGroups", 
    "_DEFUALT_MINIMAP_DIMENSION", 
    "_IMAGE_PATH_FORMATTER", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "minimap_utils", 
    "plugins", 
    "settings", 
    "typing", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addEntry", 
    "delEntry", 
    "invoke", 
    "move", 
    "playSound2D", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.InputKeyMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesEntriesPlugin__addMarkerToZone", 
    "_MapZonesEntriesPlugin__addTransromedZone", 
    "_MapZonesEntriesPlugin__removeMarkerFromZone", 
    "_MapZonesEntriesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "_onTransformedZoneRemoved", 
    "_onZoneTransformed", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addMarkerToZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addTransromedZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__removeMarkerFromZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__updateProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onMarkerFromZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onMarkerProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onMarkerToZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneMarker, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onTransformedZoneRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onZoneTransformed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_MinimapComponent__createComponent", 
    "_MinimapComponent__destroyComponent", 
    "_MinimapComponent__logEntryError", 
    "_createFlashComponent", 
    "_dispose", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "addEntry", 
    "applyNewSize", 
    "canChangeAlpha", 
    "delEntry", 
    "getBoundingBox", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getComponent", 
    "getImagePath", 
    "getMinimapDimensions", 
    "getPlugin", 
    "getPlugins", 
    "hasMinimapGrid", 
    "invoke", 
    "isModalViewShown", 
    "move", 
    "onMinimapClicked", 
    "playSound2D", 
    "sessionProvider", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._MinimapComponent__createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._MinimapComponent__destroyComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._MinimapComponent__logEntryError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._createFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._getFlashName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._getMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._getMinimapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._processMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.canChangeAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getBoundingBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getCellIdFromPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, boundingBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getCellName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, minimapTexture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "applyNewSize", 
    "as_clearScenarioEventS", 
    "as_disableHintPanelS", 
    "as_enableHintPanelWithDataS", 
    "as_initPrebattleSizeS", 
    "as_setAlphaS", 
    "as_setBackgroundS", 
    "as_setScenarioEventS", 
    "as_setScenarioEventVisibleS", 
    "as_setSizeS", 
    "as_setVisibleS", 
    "as_showVehiclesNameS", 
    "as_updateHintPanelDataS", 
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_clearScenarioEventS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_disableHintPanelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_enableHintPanelWithDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStrategicArtyView, isSPG)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_initPrebattleSizeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferableSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setAlphaS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, path)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setScenarioEventS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, path, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setScenarioEventVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setSizeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_showVehiclesNameS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_updateHintPanelDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStrategicArtyView, isSPG)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_MinimapPluginsCollection__onCameraChanged", 
    "_MinimapPluginsCollection__onSettingsChanged", 
    "applyNewSize", 
    "initControlMode", 
    "onMinimapClicked", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection._MinimapPluginsCollection__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection._MinimapPluginsCollection__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component._DEFUALT_MINIMAP_DIMENSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component._IMAGE_PATH_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img://{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.component._logger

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

## Relationships

- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addTransromedZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MapZonesEntriesPlugin._MapZonesEntriesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.move (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._getMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getImagePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.isModalViewShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getBoundingBox (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent._getFlashName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getCellName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent.getMinimapDimensions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.move (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **INHERITS** -> gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection._MinimapPluginsCollection__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection._MinimapPluginsCollection__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapPluginsCollection.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.InputKeyMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_updateHintPanelDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setAlphaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_showVehiclesNameS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setScenarioEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_disableHintPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_enableHintPanelWithDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_clearScenarioEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_initPrebattleSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.as_setScenarioEventVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapMeta.applyNewSize (Runtime class dictionary)