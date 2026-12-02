# grinch.gui.impl.battle.missile_hud_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/grinch.gui.impl.battle.missile_hud_ctrl
- **Objects:** 107
- **Updated:** 2026-12-02 11:00:26

## Objects

### grinch.gui.impl.battle.missile_hud_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "EQUIPMENT_STAGES", 
    "EventsHandler", 
    "GrinchAbilities", 
    "IBattleSessionProvider", 
    "Matrix", 
    "MissileHudCtrl", 
    "NULL_ENTITY_ID", 
    "TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY", 
    "TRACKING_COMPONENT_NAME", 
    "TargetingStatus", 
    "VEHICLE_VIEW_STATE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "lostMarkerToggler", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler"
}

**Additional Topics:** Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.GrinchAbilities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### grinch.gui.impl.battle.missile_hud_ctrl.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.Matrix"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_disableLostMarker", 
    "_getEvents", 
    "_initEvents", 
    "_initMissileModel", 
    "_onEquipmentUpdated", 
    "_onTargetAcquired", 
    "_onTargetAcquiring", 
    "_onTargetLost", 
    "_onVehicleStateUpdated", 
    "_resetModels", 
    "_sessionProvider", 
    "dispose", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._disableLostMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initMissileModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onEquipmentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stage, prevStage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Equipment and Consumables, Battle Logic

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquiring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID, lockTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._resetModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.NULL_ENTITY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.TARGET_LOST_MARKER_DISABLE_ANIMATION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Battle Logic, Equipment and Consumables, Battle Interface and HUD

### grinch.gui.impl.battle.missile_hud_ctrl.TRACKING_COMPONENT_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

target_locking_ability

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicle Physics and Movement

### grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LOCKED", 
    "TARGETING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### grinch.gui.impl.battle.missile_hud_ctrl.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### grinch.gui.impl.battle.missile_hud_ctrl._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Logging and Diagnostics

### grinch.gui.impl.battle.missile_hud_ctrl.lostMarkerToggler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

## Relationships

- grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.TargetingStatus._member_type_ (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.preMultiply (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.perspectiveProjection (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.set (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.get (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyVector (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setElement (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setScale (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToAxis (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.postMultiply (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.lookAt (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invertOrthonormal (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.pitch (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.translation (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.yaw (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateY (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateX (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setTranslate (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateZ (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyToOrigin (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.orthogonalProjection (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.scale (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyV4Point (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.getElement (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setRotateYPR (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.roll (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.invert (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.determinant (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setZero (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.applyPoint (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.isMirrored (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.Matrix - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.Matrix.setIdentity (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.missile_hud_ctrl.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initEvents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetLost (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquired (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._onTargetAcquiring (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._initMissileModel (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._disableLostMarker (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.MissileHudCtrl._resetModels (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> grinch.gui.impl.battle.missile_hud_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.missile_hud_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- grinch.gui.impl.battle.missile_hud_ctrl.GrinchAbilities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.missile_hud_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)