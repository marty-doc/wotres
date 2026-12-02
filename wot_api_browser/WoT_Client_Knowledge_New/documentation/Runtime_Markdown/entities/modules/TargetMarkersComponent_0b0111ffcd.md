# TargetMarkersComponent

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/TargetMarkersComponent
- **Objects:** 71
- **Updated:** 2026-12-02 10:57:07

## Objects

### TargetMarkersComponent

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/TargetMarkersComponent.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AreaMarkersController", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "Math", 
    "TargetMarkersComponent", 
    "TriggersManager", 
    "absolute_import", 
    "dependency", 
    "listvalues", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_isMarkerActuallyVisibleImpl", 
    "_tickUpdate", 
    "getControllerID", 
    "getPluginID", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "sessionProvider", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController._isMarkerActuallyVisibleImpl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, distanceToArea)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController._tickUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Timers and Scheduling

### TargetMarkersComponent.AreaMarkersController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController.getPluginID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController.isMarkerActuallyVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController.removeAllMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.AreaMarkersController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.AreaMarkersController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent._isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent._isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent.keyName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.DynamicScriptComponent.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.DynamicScriptComponent"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### TargetMarkersComponent.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### TargetMarkersComponent.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### TargetMarkersComponent.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### TargetMarkersComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### TargetMarkersComponent.TargetMarkersComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_createInvisibleMarker", 
    "_createMarker", 
    "_createVisibleMarker", 
    "_deleteMarker", 
    "_deleteMarkerBySettingId", 
    "_getSettingId", 
    "_onAvatarReady", 
    "_removeMarker", 
    "addMarker", 
    "onDestroy", 
    "onTriggerActivated", 
    "removeMarkers", 
    "sessionProvider"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "TriggersManager.ITriggerListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._createInvisibleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, settings, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._createVisibleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, settings, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetId, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._deleteMarkerBySettingId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetId, settingId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._getSettingId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetId, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent._removeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent.addMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerSetting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent.onTriggerActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.TargetMarkersComponent.removeMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "TargetMarkersComponent.TargetMarkersComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### TargetMarkersComponent.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Battle Interface and HUD

## Relationships

- TargetMarkersComponent.DynamicScriptComponent - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TargetMarkersComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TargetMarkersComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TargetMarkersComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TargetMarkersComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TargetMarkersComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TargetMarkersComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_METHOD** -> TargetMarkersComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TargetMarkersComponent.DynamicScriptComponent - **DECLARES_PROPERTY** -> TargetMarkersComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- TargetMarkersComponent.TargetMarkersComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TargetMarkersComponent.TargetMarkersComponent - **INHERITS** -> TriggersManager.ITriggerListener (Runtime class __bases__)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._createMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._deleteMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._onAvatarReady (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent.onTriggerActivated (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._createInvisibleMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent.removeMarkers (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent.addMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._removeMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent.onDestroy (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._createVisibleMarker (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._deleteMarkerBySettingId (Runtime class dictionary)
- TargetMarkersComponent.TargetMarkersComponent - **DECLARES_METHOD** -> TargetMarkersComponent.TargetMarkersComponent._getSettingId (Runtime class dictionary)
- TargetMarkersComponent - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- TargetMarkersComponent - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- TargetMarkersComponent.AreaMarkersController - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController (Runtime class __bases__)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController._tickUpdate (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.spaceLoadCompleted (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.stopControl (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.startControl (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.getControllerID (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.isMarkerActuallyVisible (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.getPluginID (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController._isMarkerActuallyVisibleImpl (Runtime class dictionary)
- TargetMarkersComponent.AreaMarkersController - **DECLARES_METHOD** -> TargetMarkersComponent.AreaMarkersController.removeAllMarkers (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TargetMarkersComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TargetMarkersComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TargetMarkersComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.start (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TargetMarkersComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TargetMarkersComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_PROPERTY** -> TargetMarkersComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TargetMarkersComponent.IBattleSessionProvider - **DECLARES_METHOD** -> TargetMarkersComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TargetMarkersComponent - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- TargetMarkersComponent - **IMPORTS** -> Math (Runtime module namespace reference)