# AvatarInputHandler.gun_marker_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/AvatarInputHandler.gun_marker_ctrl
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:41

## Objects

### AvatarInputHandler.gun_marker_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/gun_marker_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 72, 
  "attribute_names": [
    "AimingSystems", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "DestructibleEntity", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "GunMarkerEvent", 
    "GunMarkerState", 
    "IBattleSessionProvider", 
    "IGunMarkerController", 
    "ISettingsCore", 
    "MODERN_HE_DAMAGE_ABSORPTION_FACTOR", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS", 
    "Math", 
    "VEHICLE_TRACE_BACKWARD_LENGTH", 
    "VEHICLE_TRACE_FORWARD_LENGTH", 
    "VehicleEntity", 
    "_ArcadeArtilleryHitMarkerController", 
    "_ArtyHitMarkerController", 
    "_BASE_PIERCING_PERCENT", 
    "_BINDING_ID", 
    "_CrosshairShotResults", 
    "_DebugGunMarkersDecorator", 
    "_DefaultGunMarkerController", 
    "_DualAccMarkerController", 
    "_ENABLED_MAX_PROJECTION_CHECK", 
    "_EmptyGunMarkerController", 
    "_GunMarkerController", 
    "_GunMarkersDPFactory", 
    "_GunMarkersDecorator", 
    "_IS_EXTENDED_GUN_MARKER_ENABLED", 
    "_MARKER_FLAG", 
    "_MARKER_TYPE", 
    "_MAX_PROJECTION_ANGLE", 
    "_MAX_PROJECTION_ANGLE_COS", 
    "_SHOT_RESULT", 
    "_SPGGunMarkerController", 
    "_StandardShotResult", 
    "_USE_DEBUG_MARKERS_DECORATOR", 
    "_calcScale", 
    "_computePiercingPowerRandomizationImpl", 
    "_logger", 
    "_makeWorldMatrix", 
    "_setupGunMarkerSizeLimits", 
    "absolute_import", 
    "aih_constants", 
    "aih_global_binding", 
    "almostZero", 
    "computePiercingPowerAtDist", 
    "constants", 
    "createArcadeArtilleryHit", 
    "createArtyHit", 
    "createGunMarker", 
    "createShotResultResolver", 
    "dependency", 
    "division", 
    "g_eventBus", 
    "logging", 
    "math", 
    "namedtuple", 
    "round_py2_style", 
    "typing", 
    "useClientGunMarker", 
    "useDefaultGunMarkers", 
    "useServerGunMarker"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Aiming and Accuracy, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_DestructibleEntity__checkStateTriggers", 
    "_DestructibleEntity__setDamageStickers", 
    "_DestructibleEntity__setDamageStickersDelayed", 
    "_DestructibleEntity__setPickingEnabled", 
    "_DestructibleEntity__updateState", 
    "collideSegmentExt", 
    "drawEdge", 
    "getGuiNode", 
    "getMatinfo", 
    "getStateBounds", 
    "isAlive", 
    "isDestroyed", 
    "isDestructibleComponent", 
    "isPlayerTeam", 
    "onEnterWorld", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "prerequisites", 
    "removeEdge", 
    "set_damageStickers", 
    "set_health", 
    "set_isActive", 
    "showDamageFromExplosion", 
    "showDamageFromShot"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__checkStateTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Timers and Scheduling, Aiming and Accuracy, BigWorld Engine, Damage and Destruction

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setPickingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getGuiNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getStateBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestructibleComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, attackerID, attackReasonID, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_health

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, damage, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Visual Effects

### AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitEffectCode, damage, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.DestructibleEntity"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.GunMarkerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "UPDATE_PIERCING_DATA", 
    "UPDATE_TRACKED_GUN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Aiming and Accuracy, Events and Handlers, Equipment and Consumables, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.GunMarkerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "fromGunMarkerInfo"
  ], 
  "bases": [
    "aih_constants.GunMarkerState"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.GunMarkerState.fromGunMarkerInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.GunMarkerState"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider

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

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Aiming and Accuracy, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Aiming and Accuracy, Battle Logic, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Client-Server Communication, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Battle Logic, Visual Effects, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Aiming and Accuracy, Ballistics and Shells, Battle Logic, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.ISettingsCore"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.MODERN_HE_DAMAGE_ABSORPTION_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.VEHICLE_TRACE_BACKWARD_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.VEHICLE_TRACE_FORWARD_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

**Additional Topics:** Vehicles

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

**Additional Topics:** Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

**Additional Topics:** Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.gun_marker_ctrl.VehicleEntity"
}

### AvatarInputHandler.gun_marker_ctrl._BASE_PIERCING_PERCENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CRIT_ONLY_SHOT_RESULT", 
    "_CrosshairShotResults__collectDebugPiercingData", 
    "_CrosshairShotResults__isDestructibleComponent", 
    "_CrosshairShotResults__sendDebugInfo", 
    "_CrosshairShotResults__sessionProvider", 
    "_CrosshairShotResults__shotResultDefault", 
    "_CrosshairShotResults__shotResultModernHE", 
    "_MAX_HIT_ANGLE_BOUND", 
    "_PP_RANDOM_ADJUSTMENT_MAX", 
    "_PP_RANDOM_ADJUSTMENT_MIN", 
    "_SHELL_EXTRA_DATA", 
    "_computePenetrationArmor", 
    "_computePiercingPowerRandomization", 
    "_getAllCollisionDetails", 
    "_shouldRicochet", 
    "getShotResult", 
    "shellExtraData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__collectDebugPiercingData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, piercingList, penetrationArmor, hitAngleCos, minPPower, maxPPower, piercingPercent, matInfo, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__isDestructibleComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, entity, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__sendDebugInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, gunMarker, collisionsDetails, fullPiercingPower, shell, minPP, maxPP, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultModernHE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, gunMarker, collisionsDetails, fullPiercingPower, shell, minPP, maxPP, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePenetrationArmor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shell, hitAngleCos, matInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Armor and Protection, Damage and Destruction, Equipment and Consumables

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePiercingPowerRandomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._getAllCollisionDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, direction, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._shouldRicochet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shell, hitAngleCos, matInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults.getShotResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults.shellExtraData

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

shellExtraData(hasNormalization, mayRicochet, checkCaliberForRicochet, hasPenetrationLoss)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults"
}

**Additional Topics:** Penetration and Ricochets, Aiming and Accuracy

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DebugGunMarkersDecorator__onTrackedGunUpdate", 
    "create", 
    "destroy", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator._DebugGunMarkersDecorator__onTrackedGunUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_DefaultGunMarkerController__checkAndRecalculateIfPositionInExtremeProjection", 
    "_DefaultGunMarkerController__onScaleChanged", 
    "_DefaultGunMarkerController__updateScreenRatio", 
    "_OFFSET_DEFAULT_INERTNESS", 
    "_OFFSET_SLOWDOWN_INERTNESS", 
    "_getMarkerSize", 
    "_replayReader", 
    "_replayWriter", 
    "create", 
    "destroy", 
    "enable", 
    "getSizes", 
    "onRecreateDevice", 
    "setSizes", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__checkAndRecalculateIfPositionInExtremeProjection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positionMatrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__onScaleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__updateScreenRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._getMarkerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replayCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayWriter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replayCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.getSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.setSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSizes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getMarkerSize", 
    "_replayReader", 
    "_replayWriter"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._getMarkerSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayReader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replayCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayWriter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replayCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._ENABLED_MAX_PROJECTION_CHECK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setPosition", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_gunMarkersFlags", 
    "_updateMatrixProvider", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getPosition", 
    "getSizes", 
    "onRecreateDevice", 
    "reset", 
    "setFlag", 
    "setPosition", 
    "setSizes", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController._updateMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSizes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkerController.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GunMarkersDPFactory__clientDataProvider", 
    "_GunMarkersDPFactory__clientSPGDataProvider", 
    "_GunMarkersDPFactory__dualAccDataProvider", 
    "_GunMarkersDPFactory__serverDataProvider", 
    "_GunMarkersDPFactory__serverSPGDataProvider", 
    "_makeDefaultProvider", 
    "_makeSPGProvider", 
    "getClientProvider", 
    "getClientSPGProvider", 
    "getDualAccuracyProvider", 
    "getServerProvider", 
    "getServerSPGProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeDefaultProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeSPGProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientSPGProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getDualAccuracyProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory"
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_GunMarkersDecorator__clientState", 
    "_GunMarkersDecorator__dualAccState", 
    "_GunMarkersDecorator__gunMarkersFlags", 
    "_GunMarkersDecorator__serverState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getPosition", 
    "getSizes", 
    "onRecreateDevice", 
    "reset", 
    "setFlag", 
    "setPosition", 
    "setSizes", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl.IGunMarkerController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positive, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setSizes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newSizes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._IS_EXTENDED_GUN_MARKER_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._MARKER_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._MARKER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SHOT_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "EMPTY", 
    "GREAT_PIERCED", 
    "LITTLE_PIERCED", 
    "NOT_PIERCED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BIG_RELAX_TIME", 
    "_SPGGunMarkerController__getCurrentRelaxTime", 
    "_SPGGunMarkerController__onGunShotChanged", 
    "_SPGGunMarkerController__updateRelaxTime", 
    "_getCurrentShotInfo", 
    "_gunRotator", 
    "_shotGravity", 
    "_shotSpeed", 
    "_size", 
    "_update", 
    "_updateDispersionData", 
    "disable", 
    "enable", 
    "reset", 
    "update"
  ], 
  "bases": [
    "AvatarInputHandler.gun_marker_ctrl._GunMarkerController"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__getCurrentRelaxTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__onGunShotChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__updateRelaxTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._getCurrentShotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._updateDispersionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._StandardShotResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_StandardShotResult__sessionProvider", 
    "getShotResult"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._StandardShotResult.getShotResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.gun_marker_ctrl._StandardShotResult"
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl._USE_DEBUG_MARKERS_DECORATOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._calcScale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (worldMatrix, size)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._computePiercingPowerRandomizationImpl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (piercingPowerRandomization, minimum, maximum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._logger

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

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._makeWorldMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (positionMatrix)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl._setupGunMarkerSizeLimits

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.almostZero

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.computePiercingPowerAtDist

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (piercingPowerDescription, dist, maxDist, piercingMultiplier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.createArcadeArtilleryHit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (artyEquipmentUDO, areaRadius)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy

### AvatarInputHandler.gun_marker_ctrl.createArtyHit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (artyEquipmentUDO, areaRadius)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.createGunMarker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isStrategic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.createShotResultResolver

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Damage and Destruction, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Vehicle Customization, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.gun_marker_ctrl.useDefaultGunMarkers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### AvatarInputHandler.gun_marker_ctrl.useServerGunMarker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._getMarkerSize (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayReader (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DualAccMarkerController._replayWriter (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePiercingPowerRandomization (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultDefault (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults.getShotResult (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__sendDebugInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._computePenetrationArmor (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__shotResultModernHE (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__collectDebugPiercingData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults.shellExtraData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._CrosshairShotResults__isDestructibleComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._shouldRicochet (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._CrosshairShotResults._getAllCollisionDetails (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicStateModifiers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_remoteCamera (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.show (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopGUIVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.confirmTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasSpeedometer (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.resetProperties (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_dotEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMasterVehID (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isBlockingCapture (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.speedInfo (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showSplashHitEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onExtraHitted (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_health (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_enhancements (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startGUIVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSpeed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_engineMode (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getStunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopExtras (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showAmmoBayEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.reload (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_publicInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perks (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_vehPostProgression (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showRammingEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.notifyInputKeysDown (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isMainMultiGun (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.cameraTargetMatrix (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onVehiclePickup (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.label (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getDescr (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setupsIndexes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.twinGunIndexes (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_setups (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addModel (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVseContextInstance (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_stunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_burnoutLevel (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_disabledSwitches (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isCrewActive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsScroll (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.turnoffThrottle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetached (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getAimParams (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getExtraHitPoint (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.calcMaxComponentIdx (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isSpeedCapturing (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDynamicComponentCreated (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.maxHealth (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isStrafing (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.delModel (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getServerGunAngles (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.hasMovingFlags (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_crewCompactDescrs (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isAlive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.stopVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeCameraCollider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollFilters (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.showShooting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringFilters (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.startVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.dualGunIndex (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateTimeBetweenShots (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.quickShellChangerIsActive (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onArenaDestroyed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onPushed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isOnFire (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_steeringAngles (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDebuffEffectApplied (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateStunInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_siegeState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.addCameraCollider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_gunAnglesPacked (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getGunBurstParams (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isScout (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__logVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.activeGunIndexes (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isWheeledTech (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.typeCompDescr (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_isHidden (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_wheelsState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_perksRibbonNotify (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.refreshNationalVoice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.events (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.updateLaserSight (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.removeEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.deferredRespawnVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__getImpulse (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isTrackWithinTrack (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getBounds (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.battleModifiers (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.drawEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onSiegeStateUpdated (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.set_postmortemViewPointName (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.isEnteringWorld (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onActiveDualGunChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.onDestroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.VehicleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.VehicleEntity.getOptionalDevices (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.GunMarkerState - **INHERITS** -> aih_constants.GunMarkerState (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.GunMarkerState - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.GunMarkerState.fromGunMarkerInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_health (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_isActive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestructibleComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isAlive (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getGuiNode (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.drawEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.getStateBounds (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.prerequisites (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__setPickingEnabled (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__checkStateTriggers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.removeEdge (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity._DestructibleEntity__updateState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.DestructibleEntity - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.DestructibleEntity.isDestroyed (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl._StandardShotResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._StandardShotResult - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._StandardShotResult.getShotResult (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._MARKER_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setFlag (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl.GunMarkerEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SHOT_RESULT - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl._MARKER_TYPE - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController._updateMatrixProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setFlag (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDecorator (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator._DebugGunMarkersDecorator__onTrackedGunUpdate (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DebugGunMarkersDecorator.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._EmptyGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__updateRelaxTime (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__getCurrentRelaxTime (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._getCurrentShotInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._updateDispersionData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController._SPGGunMarkerController__onGunShotChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> aih_constants (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._GunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__updateScreenRatio (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._getMarkerSize (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__onScaleChanged (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayWriter (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._replayReader (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController._DefaultGunMarkerController__checkAndRecalculateIfPositionInExtremeProjection (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._DefaultGunMarkerController.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeSPGProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientSPGProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getDualAccuracyProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory._makeDefaultProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getServerSPGProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._GunMarkersDPFactory.getClientProvider (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.getPointsInside (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._ArtyHitMarkerController__tick (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._getCurrentShotInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController._updateDispersionData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArtyHitMarkerController.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController - **INHERITS** -> AvatarInputHandler.gun_marker_ctrl._SPGGunMarkerController (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController.getPointsInside (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController._getCurrentShotInfo (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl._ArcadeArtilleryHitMarkerController._updateDispersionData (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.gun_marker_ctrl._BINDING_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.reset (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.enable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.create (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.update (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setFlag (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.disable (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.getPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.destroy (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setPosition (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setVisible (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.setSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.IGunMarkerController - **DECLARES_METHOD** -> AvatarInputHandler.gun_marker_ctrl.IGunMarkerController.getSizes (Runtime class dictionary)
- AvatarInputHandler.gun_marker_ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)