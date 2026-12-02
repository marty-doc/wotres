# Radar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Radar
- **Objects:** 76
- **Updated:** 2026-12-02 10:57:02

## Objects

### Radar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/Radar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "Radar", 
    "Vector3", 
    "absolute_import", 
    "dependency"
  ]
}

### Radar.IBattleDynamicObjectsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### Radar.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### Radar.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### Radar.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### Radar.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider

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

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction

### Radar.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Radar.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### Radar.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Controls and Input, Social Features and Communication

### Radar.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Security and Validation, Vehicles

### Radar.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### Radar.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Radar.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Radar.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### Radar.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Missions and Objectives

### Radar.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Radar.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Vehicles

### Radar.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Radar.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Radar.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### Radar.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Radar.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components

### Radar.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Vehicles

### Radar.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Vehicles

### Radar.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Vehicles

### Radar.Radar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Radar__dynObjectsCache", 
    "_Radar__playEffect", 
    "_Radar__sessionProvider", 
    "activatePatrickEffect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "refreshRadar", 
    "set_radarReadinessTime", 
    "set_radarReady"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### Radar.Radar._Radar__playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

**Additional Topics:** Visual Effects

### Radar.Radar.activatePatrickEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

**Additional Topics:** Visual Effects

### Radar.Radar.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.refreshRadar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.set_radarReadinessTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

### Radar.Radar.set_radarReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Radar"
}

### Radar.Vector3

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

### Radar.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

**Additional Topics:** Store and Purchases

### Radar.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

**Additional Topics:** Controls and Input

### Radar.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

**Additional Topics:** Controls and Input

### Radar.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

**Additional Topics:** Store and Purchases

### Radar.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Radar.Vector3"
}

### Radar.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Radar.Vector3"
}

## Relationships

- Radar - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- Radar.Radar - **INHERITS** -> BigWorld.DynamicScriptComponent (Runtime class __bases__)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar.set_radarReady (Runtime class dictionary)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar.refreshRadar (Runtime class dictionary)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar._Radar__playEffect (Runtime class dictionary)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar.activatePatrickEffect (Runtime class dictionary)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar.onEnterWorld (Runtime class dictionary)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar.set_radarReadinessTime (Runtime class dictionary)
- Radar.Radar - **DECLARES_METHOD** -> Radar.Radar.onLeaveWorld (Runtime class dictionary)
- Radar.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.set (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.flatDistTo (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.distTo (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.pitch (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.distSqrTo (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.cross2D (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.scale (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.angle (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.setVector (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.yaw (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.getVector (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.isZero (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.lengthSquared (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.tuple (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.normalise (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.setPitchYaw (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.isReference (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.z (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.list (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.signedAngle (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.flatDistSqrTo (Runtime class dictionary)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.length (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.y (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_PROPERTY** -> Radar.Vector3.x (Runtime property descriptor)
- Radar.Vector3 - **DECLARES_METHOD** -> Radar.Vector3.dot (Runtime class dictionary)
- Radar - **IMPORTS** -> CGF (Runtime module namespace reference)
- Radar - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- Radar - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- Radar.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_PROPERTY** -> Radar.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_PROPERTY** -> Radar.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_PROPERTY** -> Radar.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.start (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.exit (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_PROPERTY** -> Radar.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.stop (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_PROPERTY** -> Radar.IBattleSessionProvider.shared (Runtime property descriptor)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_PROPERTY** -> Radar.IBattleSessionProvider.invitations (Runtime property descriptor)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Radar.IBattleSessionProvider - **DECLARES_METHOD** -> Radar.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- Radar.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> Radar.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> Radar.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> Radar.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- Radar.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> Radar.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)