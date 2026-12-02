# StaticDeathZone

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/StaticDeathZone
- **Objects:** 76
- **Updated:** 2026-12-02 10:57:06

## Objects

### StaticDeathZone

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/StaticDeathZone.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "DEATH_ZONE_MASK_PATTERN", 
    "DeathZoneMarkerHandler", 
    "Event", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "LimitedVisibilityEntity", 
    "Math", 
    "StaticDeathZone", 
    "_TIME_TO_STOP_FIRE_ON_LEAVE_ZONE", 
    "absolute_import", 
    "dependency", 
    "functools", 
    "g_playerEvents", 
    "nextTick", 
    "random", 
    "vehicles"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.DEATH_ZONE_MASK_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

deathzone_mask_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.DeathZoneMarkerHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "SEARCH_RADIUS_EXTENSION", 
    "_tickUpdate", 
    "destroy", 
    "getBorderModel", 
    "onVehicleEnteredZone", 
    "onVehicleLeftZone", 
    "sessionProvider", 
    "setVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Interface and HUD, Maps and Environment

### StaticDeathZone.DeathZoneMarkerHandler._tickUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler"
}

**Additional Topics:** Events and Handlers, Battle Interface and HUD, Maps and Environment, Timers and Scheduling

### StaticDeathZone.DeathZoneMarkerHandler.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler"
}

**Additional Topics:** Damage and Destruction, Events and Handlers, Battle Interface and HUD, Maps and Environment

### StaticDeathZone.DeathZoneMarkerHandler.getBorderModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, borderID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Battle Interface and HUD, Maps and Environment

### StaticDeathZone.DeathZoneMarkerHandler.onVehicleEnteredZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler"
}

**Additional Topics:** Events and Handlers, Battle Interface and HUD, Maps and Environment, Vehicles

### StaticDeathZone.DeathZoneMarkerHandler.onVehicleLeftZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler"
}

**Additional Topics:** Events and Handlers, Battle Interface and HUD, Maps and Environment, Vehicles

### StaticDeathZone.DeathZoneMarkerHandler.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.DeathZoneMarkerHandler"
}

**Additional Topics:** Events and Handlers, Battle Interface and HUD, Maps and Environment

### StaticDeathZone.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Social Features and Communication

### StaticDeathZone.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Maps and Environment, Social Features and Communication

### StaticDeathZone.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Security and Validation, Vehicles

### StaticDeathZone.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Replays and Battle Recording

### StaticDeathZone.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Maps and Environment, Missions and Objectives

### StaticDeathZone.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Maps and Environment

### StaticDeathZone.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Maps and Environment, Vehicles

### StaticDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Maps and Environment, Vehicles

### StaticDeathZone.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Maps and Environment

### StaticDeathZone.LimitedVisibilityEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "EmptyEntity.EmptyEntity"
  ]
}

**Additional Topics:** BigWorld Engine, Detection and Visibility, Entities and Components, Maps and Environment

### StaticDeathZone.StaticDeathZone

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_StaticDeathZone__setCallbackOnLeaveDeathZone", 
    "_createMarker", 
    "_getVehicleUnderFire", 
    "_onAvatarReady", 
    "_onAvatarVehicleChanged", 
    "_onLeaveDeathZone", 
    "_playDamageEffect", 
    "_removeMarker", 
    "_updateVehicleUnderFire", 
    "getClosestPoint", 
    "isAvatarReady", 
    "masks", 
    "onActiveChanged", 
    "onDamage", 
    "onDeathZoneDamage", 
    "onDeathZoneNotification", 
    "onDynamicComponentCreated", 
    "onEnterWorld", 
    "onEntityEnteredInZone", 
    "onEntityLeftZone", 
    "onLeaveWorld", 
    "onVehicleEntered", 
    "onVehicleLeft", 
    "sessionProvider", 
    "set_isActive", 
    "visual"
  ], 
  "bases": [
    "LimitedVisibilityEntity.LimitedVisibilityEntity"
  ]
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Maps and Environment

### StaticDeathZone.StaticDeathZone._createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Battle Interface and HUD, Maps and Environment

### StaticDeathZone.StaticDeathZone._getVehicleUnderFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment, Vehicles

### StaticDeathZone.StaticDeathZone._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Maps and Environment

### StaticDeathZone.StaticDeathZone._onAvatarVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Maps and Environment, Vehicles

### StaticDeathZone.StaticDeathZone._onLeaveDeathZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone._playDamageEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, vfx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Maps and Environment

### StaticDeathZone.StaticDeathZone._removeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Battle Interface and HUD, Maps and Environment

### StaticDeathZone.StaticDeathZone._updateVehicleUnderFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment, Vehicles

### StaticDeathZone.StaticDeathZone.getClosestPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, searchRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone.isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Entities and Components, Maps and Environment

### StaticDeathZone.StaticDeathZone.masks

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone.onActiveChanged

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone.onDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Damage and Destruction, Maps and Environment

### StaticDeathZone.StaticDeathZone.onDeathZoneDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, vfx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Damage and Destruction, Maps and Environment

### StaticDeathZone.StaticDeathZone.onDeathZoneNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show, entityID, timeToStrike, waveDuration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment, Social Features and Communication

### StaticDeathZone.StaticDeathZone.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### StaticDeathZone.StaticDeathZone.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone.onEntityEnteredInZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Maps and Environment

### StaticDeathZone.StaticDeathZone.onEntityLeftZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Maps and Environment

### StaticDeathZone.StaticDeathZone.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone.onVehicleEntered

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment, Vehicles

### StaticDeathZone.StaticDeathZone.onVehicleLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment, Vehicles

### StaticDeathZone.StaticDeathZone.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.StaticDeathZone.visual

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StaticDeathZone.StaticDeathZone"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone._TIME_TO_STOP_FIRE_ON_LEAVE_ZONE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Maps and Environment

### StaticDeathZone.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Events and Handlers, Maps and Environment

### StaticDeathZone.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment, Timers and Scheduling

## Relationships

- StaticDeathZone - **IMPORTS** -> functools (Runtime module namespace reference)
- StaticDeathZone - **IMPORTS** -> random (Runtime module namespace reference)
- StaticDeathZone.LimitedVisibilityEntity - **INHERITS** -> EmptyEntity.EmptyEntity (Runtime class __bases__)
- StaticDeathZone.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZone.IBattleSessionProvider.dynamic (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZone.IBattleSessionProvider.battleCache (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZone.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.start (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.exit (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZone.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.stop (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZone.IBattleSessionProvider.shared (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_PROPERTY** -> StaticDeathZone.IBattleSessionProvider.invitations (Runtime property descriptor)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.getCtx (Runtime class dictionary)
- StaticDeathZone.IBattleSessionProvider - **DECLARES_METHOD** -> StaticDeathZone.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **INHERITS** -> LimitedVisibilityEntity.LimitedVisibilityEntity (Runtime class __bases__)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onVehicleEntered (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onVehicleLeft (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._playDamageEffect (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_PROPERTY** -> StaticDeathZone.StaticDeathZone.masks (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onDeathZoneDamage (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._removeMarker (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.set_isActive (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_PROPERTY** -> StaticDeathZone.StaticDeathZone.visual (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onDamage (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onDeathZoneNotification (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onLeaveWorld (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._getVehicleUnderFire (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._createMarker (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_PROPERTY** -> StaticDeathZone.StaticDeathZone.onActiveChanged (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._updateVehicleUnderFire (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._onAvatarReady (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onEnterWorld (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onEntityLeftZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onDynamicComponentCreated (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.getClosestPoint (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._StaticDeathZone__setCallbackOnLeaveDeathZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._onAvatarVehicleChanged (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_PROPERTY** -> StaticDeathZone.StaticDeathZone.isAvatarReady (Runtime property descriptor)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone.onEntityEnteredInZone (Runtime class dictionary)
- StaticDeathZone.StaticDeathZone - **DECLARES_METHOD** -> StaticDeathZone.StaticDeathZone._onLeaveDeathZone (Runtime class dictionary)
- StaticDeathZone - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- StaticDeathZone - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- StaticDeathZone.DeathZoneMarkerHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- StaticDeathZone.DeathZoneMarkerHandler - **DECLARES_METHOD** -> StaticDeathZone.DeathZoneMarkerHandler._tickUpdate (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler - **DECLARES_METHOD** -> StaticDeathZone.DeathZoneMarkerHandler.onVehicleEnteredZone (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler - **DECLARES_METHOD** -> StaticDeathZone.DeathZoneMarkerHandler.onVehicleLeftZone (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler - **DECLARES_METHOD** -> StaticDeathZone.DeathZoneMarkerHandler.destroy (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler - **DECLARES_METHOD** -> StaticDeathZone.DeathZoneMarkerHandler.getBorderModel (Runtime class dictionary)
- StaticDeathZone.DeathZoneMarkerHandler - **DECLARES_METHOD** -> StaticDeathZone.DeathZoneMarkerHandler.setVisible (Runtime class dictionary)
- StaticDeathZone - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- StaticDeathZone - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- StaticDeathZone - **IMPORTS** -> Event (Runtime module namespace reference)
- StaticDeathZone - **IMPORTS** -> Math (Runtime module namespace reference)