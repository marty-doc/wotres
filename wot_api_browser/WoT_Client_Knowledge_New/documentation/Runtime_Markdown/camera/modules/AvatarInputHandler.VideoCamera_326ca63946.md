# AvatarInputHandler.VideoCamera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.VideoCamera
- **Objects:** 216
- **Updated:** 2026-12-02 10:56:40

## Objects

### AvatarInputHandler.VideoCamera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/VideoCamera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AimingSystems", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DetachedTurret", 
    "GUI", 
    "IBattleSessionProvider", 
    "ICamera", 
    "KeySensor", 
    "Keys", 
    "Math", 
    "Matrix", 
    "TimeDeltaMeter", 
    "Vector3", 
    "VideoCamera", 
    "_AlignerToLand", 
    "_Inertia", 
    "_InertiaScalar", 
    "_VehicleBounder", 
    "_VehiclePicker", 
    "absolute_import", 
    "collideDynamicAndStatic", 
    "dependency", 
    "division", 
    "gui_event_dispatcher", 
    "isPlayerAvatar", 
    "math", 
    "math_utils", 
    "time", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.VideoCamera.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.DetachedTurret

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_DetachedTurret__checkIsBeingPulled", 
    "_DetachedTurret__createAndAttachStickers", 
    "_DetachedTurret__getModels", 
    "_DetachedTurret__prepareModelAssembler", 
    "allTurrets", 
    "changeAppearanceVisibility", 
    "drawEdge", 
    "hide", 
    "isAlive", 
    "onActivated", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onStaticCollision", 
    "playDetachmentEffects", 
    "prerequisites", 
    "reload", 
    "removeEdge", 
    "set_isCollidingWithWorld", 
    "set_isUnderWater", 
    "show", 
    "showDamageFromShot", 
    "stopDetachmentEffects", 
    "update"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__checkIsBeingPulled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__createAndAttachStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__getModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__prepareModelAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.DetachedTurret.changeAppearanceVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.DetachedTurret.drawEdge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.onActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.playDetachmentEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.DetachedTurret.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.removeEdge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.set_isCollidingWithWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.set_isUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.DetachedTurret.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, effectsIndex, prefabEffectsIndex, shellVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.DetachedTurret.stopDetachmentEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.DetachedTurret.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Controls and Input, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, User Interface, Battle Logic, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.ICamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "applyDistantImpulse", 
    "applyImpulse", 
    "autoUpdate", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getConfigValue", 
    "getReasonsAffectCameraDirectly", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.autoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.ICamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.ICamera.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz, updatedByKeyboard)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.KeySensor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addVelocity", 
    "evaluateSensitivityKeys", 
    "handleKeyEvent", 
    "reset", 
    "resetKeys", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.KeySensor.addVelocity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.KeySensor.evaluateSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.KeySensor.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.KeySensor.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.KeySensor.resetKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.KeySensor.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.VideoCamera.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.VideoCamera.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.TimeDeltaMeter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.TimeDeltaMeter"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_VideoCamera__calcCurrentDeltaAdjusted", 
    "_VideoCamera__calcFov", 
    "_VideoCamera__clampPR", 
    "_VideoCamera__clampYPR", 
    "_VideoCamera__getAlignedToPointPosition", 
    "_VideoCamera__getLookAtYPR", 
    "_VideoCamera__getMovementDirections", 
    "_VideoCamera__inertialMovement", 
    "_VideoCamera__processBindToVehicleKey", 
    "_VideoCamera__resetSenses", 
    "_VideoCamera__simpleMovement", 
    "_VideoCamera__switchBind", 
    "_VideoCamera__toggleView", 
    "_VideoCamera__updateSenses", 
    "_alignHeightUpdate", 
    "_checkSpaceBounds", 
    "_handleCollision", 
    "_handleKeySwitches", 
    "_handleMoveAndSensitivityKeys", 
    "_readCfg", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readZoomSettings", 
    "_setupCameraViewProvider", 
    "_update", 
    "applyImpulse", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "getBasisMProv", 
    "getCameraTransition", 
    "getReasonsAffectCameraDirectly", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "position", 
    "resetMovement", 
    "setViewMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ypr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampYPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ypr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getAlignedToPointPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rotationMat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getLookAtYPR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lookAtPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getMovementDirections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__inertialMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__processBindToVehicleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__resetSenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__simpleMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__switchBind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__toggleView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__updateSenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._alignHeightUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentPosition, shift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._checkSpaceBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPos, endPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._handleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._handleKeySwitches

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._handleMoveAndSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._readMovementSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._readRotationSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, rotationMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera._readZoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configDataSec, zoomMappings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.VideoCamera._setupCameraViewProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yprRotation, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.VideoCamera.VideoCamera._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.VideoCamera.VideoCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.getAlignerToLandClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.getBasisMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.getCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.VideoCamera.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Entities and Components, Equipment and Consumables

### AvatarInputHandler.VideoCamera.VideoCamera.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.resetMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.VideoCamera.setViewMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.VideoCamera._AlignerToLand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "MIN_HEIGHT", 
    "_getLandAt", 
    "desiredHeightShift", 
    "disable", 
    "enable", 
    "enableWithFixedHeight", 
    "enabled", 
    "getAlignedPosition", 
    "ignoreTerrain", 
    "setupLandFindingConfig", 
    "updateLandHeight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand._getLandAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.desiredHeightShift

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.enableWithFixedHeight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.getAlignedPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.ignoreTerrain

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.setupLandFindingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, upPointDistance, downPointDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._AlignerToLand.updateLandHeight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._Inertia

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "integrate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._Inertia.integrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, thrust, velocity, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._Inertia"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._InertiaScalar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "integrate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._InertiaScalar.integrate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, thrustToAdd, currentVelocity, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._InertiaScalar"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "SELECT_CHASSIS", 
    "SELECT_DETACHED_TURRET", 
    "SELECT_GUN", 
    "SELECT_LOOK_AT", 
    "SELECT_TURRET", 
    "_VehicleBounder__MAX_SELECT", 
    "_VehicleBounder__getLookAtPosition", 
    "bind", 
    "checkTurretDetachment", 
    "isBound", 
    "lookAtPosition", 
    "selectNextPlacement", 
    "selectPlacement"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder._VehicleBounder__getLookAtPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder.bind

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder.checkTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder.isBound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder.lookAtPosition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder.selectNextPlacement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehicleBounder.selectPlacement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, placement)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehiclePicker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "pick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera._VehiclePicker.pick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.VideoCamera._VehiclePicker"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.collideDynamicAndStatic

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.VideoCamera.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- AvatarInputHandler.VideoCamera.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.TimeDeltaMeter - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.VideoCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.VideoCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__processBindToVehicleKey (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__switchBind (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._handleKeySwitches (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__resetSenses (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__toggleView (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._alignHeightUpdate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._setupCameraViewProvider (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.create (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._handleMoveAndSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.getBasisMProv (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__updateSenses (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__inertialMovement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampYPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getLookAtYPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.resetMovement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._readZoomSettings (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.setViewMatrix (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getMovementDirections (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__simpleMovement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getAlignedToPointPosition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.VideoCamera.position (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcFov (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.VideoCamera.getCameraTransition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._VehicleBounder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera._VehicleBounder.isBound (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._VehicleBounder.bind (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._VehicleBounder.selectPlacement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._VehicleBounder._VehicleBounder__getLookAtPosition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera._VehicleBounder.lookAtPosition (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._VehicleBounder.selectNextPlacement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._VehicleBounder.checkTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera._VehiclePicker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._VehiclePicker - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._VehiclePicker.pick (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.stopDetachmentEffects (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__createAndAttachStickers (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.show (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.changeAppearanceVisibility (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__prepareModelAssembler (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.set_isUnderWater (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__checkIsBeingPulled (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.isAlive (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.set_isCollidingWithWorld (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.drawEdge (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.onActivated (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.hide (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.prerequisites (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.playDetachmentEffects (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.reload (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret.removeEdge (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__getModels (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.KeySensor.reset (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.KeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.KeySensor.addVelocity (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.KeySensor.update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.KeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.KeySensor.resetKeys (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera._AlignerToLand - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand.enable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand.setupLandFindingConfig (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand.updateLandHeight (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera._AlignerToLand.desiredHeightShift (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera._AlignerToLand.enabled (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand.enableWithFixedHeight (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand.disable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand._getLandAt (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera._AlignerToLand.ignoreTerrain (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._AlignerToLand - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._AlignerToLand.getAlignedPosition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._Inertia - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._Inertia - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._Inertia.integrate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._InertiaScalar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._InertiaScalar - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera._InertiaScalar.integrate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera.ICamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.enable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.create (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.autoUpdate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.disable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.destroy (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.ICamera.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> time (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_PROPERTY** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider - **DECLARES_METHOD** -> AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.VideoCamera - **IMPORTS** -> BigWorld (Runtime module namespace reference)