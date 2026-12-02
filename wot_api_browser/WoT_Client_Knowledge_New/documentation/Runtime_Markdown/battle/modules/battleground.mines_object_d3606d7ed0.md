# battleground.mines_object

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.mines_object
- **Objects:** 133
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.mines_object

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/mines_object.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "CompositeLoaderMixin", 
    "EffectPlayerObject", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "Loader", 
    "Math", 
    "Matrix", 
    "MinesObject", 
    "SequenceIDGenerator", 
    "SequenceObject", 
    "SmartSequenceObject", 
    "SoundGroups", 
    "TerrainAreaObject", 
    "_CONFIG_PATH", 
    "_getEffectResourceMapping", 
    "_getSequenceResourceMapping", 
    "_idGen", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "loadComponentSystem", 
    "loadMines"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.CompositeLoaderMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CompositeLoaderMixin__invoke", 
    "_piecesNum", 
    "appendPiece", 
    "prepareCompositeLoader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.mines_object.CompositeLoaderMixin._CompositeLoaderMixin__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.mines_object.CompositeLoaderMixin._piecesNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.mines_object.CompositeLoaderMixin.appendPiece

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.mines_object.CompositeLoaderMixin.prepareCompositeLoader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.CompositeLoaderMixin"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.mines_object.EffectPlayerObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "effectList", 
    "start", 
    "stop"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.EffectPlayerObject.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.EffectPlayerObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.EffectPlayerObject.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.EffectPlayerObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.IBattleDynamicObjectsCache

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

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.mines_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.mines_object.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleDynamicObjectsCache"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider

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

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### battleground.mines_object.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Social Features and Communication

### battleground.mines_object.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### battleground.mines_object.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### battleground.mines_object.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### battleground.mines_object.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.mines_object.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battleground.mines_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### battleground.mines_object.Loader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### battleground.mines_object.Matrix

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

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.mines_object.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battleground.mines_object.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface

### battleground.mines_object.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### battleground.mines_object.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battleground.mines_object.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battleground.mines_object.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.Matrix"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_MinesObject__getSoundObjName", 
    "_MinesObject__getSoundObject", 
    "_MinesObject__isAvatarReady", 
    "_MinesObject__isFirstMine", 
    "_MinesObject__onAvatarReady", 
    "_MinesObject__playActivateMineEffects", 
    "_MinesObject__playDetonateEffects", 
    "_MinesObject__playEffectOnAvatarReady", 
    "_MinesObject__playIdleEffects", 
    "_MinesObject__playStartEffects", 
    "_MinesObject__playStopEffects", 
    "_piecesNum", 
    "activate", 
    "activateMine", 
    "deactivate", 
    "destroy", 
    "detonate", 
    "enableEnemyIdleEffect", 
    "hasActivationEffect", 
    "setActivationTimeDelay", 
    "setIsActivated", 
    "setIsEnemyMarkerEnabled", 
    "setMineNumber", 
    "setPosition"
  ], 
  "bases": [
    "battleground.components.TerrainAreaObject", 
    "battleground.component_loading.CompositeLoaderMixin"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__getSoundObjName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__getSoundObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__isAvatarReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__isFirstMine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__playActivateMineEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__playDetonateEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__playEffectOnAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__playIdleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__playStartEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject._MinesObject__playStopEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject._piecesNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.activateMine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.mines_object.MinesObject.detonate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.enableEnemyIdleEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject.hasActivationEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.mines_object.MinesObject.setActivationTimeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### battleground.mines_object.MinesObject.setIsActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.setIsEnemyMarkerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables, Battle Interface and HUD

### battleground.mines_object.MinesObject.setMineNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.MinesObject.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.MinesObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.mines_object.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "bindAndStart", 
    "enable", 
    "sequence", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceObject.bindAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceObject.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceObject.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceObject.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SequenceObject.unbind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SequenceObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SmartSequenceObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "bindAndStart"
  ], 
  "bases": [
    "battleground.components.SequenceObject"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.SmartSequenceObject.bindAndStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.SmartSequenceObject"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.TerrainAreaObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "assembleOnLoad", 
    "model", 
    "setMotor", 
    "setPosition", 
    "terrainArea"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battleground.mines_object.TerrainAreaObject.assembleOnLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.TerrainAreaObject"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battleground.mines_object.TerrainAreaObject.setMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.TerrainAreaObject"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battleground.mines_object.TerrainAreaObject.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.mines_object.TerrainAreaObject"
}

**Additional Topics:** Equipment and Consumables, Maps and Environment

### battleground.mines_object._CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### battleground.mines_object._getEffectResourceMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration

### battleground.mines_object._getSequenceResourceMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path, spaceId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battleground.mines_object._idGen

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SequenceIDGenerator__lowBound", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__sequenceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SequenceIDGenerator__highBound", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ids_generators.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### battleground.mines_object.g_playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### battleground.mines_object.loadComponentSystem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Platform and System Integration

### battleground.mines_object.loadMines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground.mines_object - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.mines_object.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.preMultiply (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.perspectiveProjection (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.set (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.get (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.applyVector (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setElement (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setScale (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.applyToAxis (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.postMultiply (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.lookAt (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.invertOrthonormal (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.pitch (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.translation (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.yaw (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setRotateY (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setRotateX (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setTranslate (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setRotateZ (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.applyToOrigin (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.orthogonalProjection (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.scale (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.applyV4Point (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.getElement (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setRotateYPR (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.roll (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.invert (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.determinant (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setZero (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.applyPoint (Runtime class dictionary)
- battleground.mines_object.Matrix - **DECLARES_PROPERTY** -> battleground.mines_object.Matrix.isMirrored (Runtime property descriptor)
- battleground.mines_object.Matrix - **DECLARES_METHOD** -> battleground.mines_object.Matrix.setIdentity (Runtime class dictionary)
- battleground.mines_object - **EXPOSES_RUNTIME_INSTANCE** -> ids_generators.SequenceIDGenerator (Instance found in module global namespace)
- battleground.mines_object - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battleground.mines_object.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.mines_object.SequenceIDGenerator - **DECLARES_PROPERTY** -> battleground.mines_object.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- battleground.mines_object.SequenceIDGenerator - **DECLARES_METHOD** -> battleground.mines_object.SequenceIDGenerator.max (Runtime class dictionary)
- battleground.mines_object.SequenceIDGenerator - **DECLARES_METHOD** -> battleground.mines_object.SequenceIDGenerator.clear (Runtime class dictionary)
- battleground.mines_object.SequenceIDGenerator - **DECLARES_METHOD** -> battleground.mines_object.SequenceIDGenerator.next (Runtime class dictionary)
- battleground.mines_object.SequenceIDGenerator - **DECLARES_PROPERTY** -> battleground.mines_object.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- battleground.mines_object.CompositeLoaderMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.mines_object.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.mines_object.CompositeLoaderMixin._CompositeLoaderMixin__invoke (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.mines_object.CompositeLoaderMixin._piecesNum (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.mines_object.CompositeLoaderMixin.appendPiece (Runtime class dictionary)
- battleground.mines_object.CompositeLoaderMixin - **DECLARES_METHOD** -> battleground.mines_object.CompositeLoaderMixin.prepareCompositeLoader (Runtime class dictionary)
- battleground.mines_object.MinesObject - **INHERITS** -> battleground.components.TerrainAreaObject (Runtime class __bases__)
- battleground.mines_object.MinesObject - **INHERITS** -> battleground.component_loading.CompositeLoaderMixin (Runtime class __bases__)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.setActivationTimeDelay (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.activate (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__getSoundObjName (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__playActivateMineEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__onAvatarReady (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.activateMine (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.setIsActivated (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__playStartEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.setPosition (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__playStopEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._piecesNum (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_PROPERTY** -> battleground.mines_object.MinesObject._MinesObject__isAvatarReady (Runtime property descriptor)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__getSoundObject (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.setMineNumber (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.deactivate (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.setIsEnemyMarkerEnabled (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__playIdleEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.detonate (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.hasActivationEffect (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.destroy (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__playDetonateEffects (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__isFirstMine (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject._MinesObject__playEffectOnAvatarReady (Runtime class dictionary)
- battleground.mines_object.MinesObject - **DECLARES_METHOD** -> battleground.mines_object.MinesObject.enableEnemyIdleEffect (Runtime class dictionary)
- battleground.mines_object.Loader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.mines_object - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- battleground.mines_object - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- battleground.mines_object.SequenceObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.mines_object.SequenceObject - **DECLARES_METHOD** -> battleground.mines_object.SequenceObject.enable (Runtime class dictionary)
- battleground.mines_object.SequenceObject - **DECLARES_METHOD** -> battleground.mines_object.SequenceObject.bindAndStart (Runtime class dictionary)
- battleground.mines_object.SequenceObject - **DECLARES_METHOD** -> battleground.mines_object.SequenceObject.stop (Runtime class dictionary)
- battleground.mines_object.SequenceObject - **DECLARES_METHOD** -> battleground.mines_object.SequenceObject.unbind (Runtime class dictionary)
- battleground.mines_object.SequenceObject - **DECLARES_METHOD** -> battleground.mines_object.SequenceObject.start (Runtime class dictionary)
- battleground.mines_object.SmartSequenceObject - **INHERITS** -> battleground.components.SequenceObject (Runtime class __bases__)
- battleground.mines_object.SmartSequenceObject - **DECLARES_METHOD** -> battleground.mines_object.SmartSequenceObject.bindAndStart (Runtime class dictionary)
- battleground.mines_object - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.mines_object.TerrainAreaObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.mines_object.TerrainAreaObject - **INHERITS** -> battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.mines_object.TerrainAreaObject - **DECLARES_METHOD** -> battleground.mines_object.TerrainAreaObject.assembleOnLoad (Runtime class dictionary)
- battleground.mines_object.TerrainAreaObject - **DECLARES_METHOD** -> battleground.mines_object.TerrainAreaObject.setPosition (Runtime class dictionary)
- battleground.mines_object.TerrainAreaObject - **DECLARES_METHOD** -> battleground.mines_object.TerrainAreaObject.setMotor (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.mines_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.mines_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.mines_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.mines_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.mines_object.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> battleground.mines_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.mines_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.mines_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.mines_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.mines_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.mines_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_PROPERTY** -> battleground.mines_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.mines_object.IBattleSessionProvider - **DECLARES_METHOD** -> battleground.mines_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.mines_object - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- battleground.mines_object.EffectPlayerObject - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.mines_object.EffectPlayerObject - **DECLARES_METHOD** -> battleground.mines_object.EffectPlayerObject.start (Runtime class dictionary)
- battleground.mines_object.EffectPlayerObject - **DECLARES_METHOD** -> battleground.mines_object.EffectPlayerObject.stop (Runtime class dictionary)
- battleground.mines_object - **IMPORTS** -> BigWorld (Runtime module namespace reference)