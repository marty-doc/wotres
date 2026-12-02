# DetachedTurret

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/DetachedTurret
- **Objects:** 157
- **Updated:** 2026-12-02 10:56:49

## Objects

### DetachedTurret

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DetachedTurret.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ArmorHitPlacement", 
    "BigWorld", 
    "CGF", 
    "ColliderTypes", 
    "DamageFromShotDecoder", 
    "DetachedTurret", 
    "DetachedTurretSystem", 
    "EffectsListPlayer", 
    "GenericComponents", 
    "LOG_DEBUG", 
    "Math", 
    "ModelBoundEffects", 
    "ModelStates", 
    "ModelsSetParams", 
    "SERVER_TICK_LENGTH", 
    "SoftException", 
    "SoundStartParam", 
    "SpecialKeyPointNames", 
    "SynchronousDetachment", 
    "TankNodeNames", 
    "TankPartNames", 
    "VEHICLE_HIT_EFFECT", 
    "VehicleEnterTimer", 
    "VehicleStickers", 
    "_HitEffects", 
    "_MIN_COLLISION_SPEED", 
    "_TurretDetachmentEffects", 
    "_logger", 
    "absolute_import", 
    "calcSurfaceMaterialNearPoint", 
    "division", 
    "game_events", 
    "getPartModelsFromDesc", 
    "logging", 
    "material_kinds", 
    "math_utils", 
    "prepareBattleOutfit", 
    "resolveShotPrefabEffect", 
    "typing", 
    "vehicle_composition", 
    "vehicles"
  ]
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.ArmorHitPlacement

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  WHEEL

  REGULAR

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "REGULAR", 
    "WHEEL", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Armor and Protection, Turrets and Guns

### DetachedTurret.ArmorHitPlacement.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

(self: handle) -> str

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ArmorHitPlacement"
}

**Additional Topics:** Armor and Protection, Turrets and Guns

### DetachedTurret.ColliderTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DamageFromShotDecoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### DetachedTurret.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DetachedTurret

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

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret._DetachedTurret__checkIsBeingPulled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret._DetachedTurret__createAndAttachStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns

### DetachedTurret.DetachedTurret._DetachedTurret__getModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.DetachedTurret._DetachedTurret__prepareModelAssembler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.DetachedTurret.changeAppearanceVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Turrets and Guns

### DetachedTurret.DetachedTurret.drawEdge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.onActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisions, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.playDetachmentEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.DetachedTurret.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.removeEdge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.set_isCollidingWithWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.set_isUnderWater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Maps and Environment, Turrets and Guns

### DetachedTurret.DetachedTurret.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurret.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points, effectsIndex, prefabEffectsIndex, shellVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Damage and Destruction, Turrets and Guns

### DetachedTurret.DetachedTurret.stopDetachmentEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.DetachedTurret.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effects)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurret"
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.DetachedTurretSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DetachedTurretActivate", 
    "DetachedTurretIterate", 
    "Reactions", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Platform and System Integration, Turrets and Guns

### DetachedTurret.DetachedTurretSystem.commonUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurretSystem"
}

**Additional Topics:** Platform and System Integration, Turrets and Guns

### DetachedTurret.DetachedTurretSystem.periodUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.DetachedTurretSystem"
}

**Additional Topics:** Platform and System Integration, Turrets and Guns

### DetachedTurret.EffectsListPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, waitForKeyOff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.effectsList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.isPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.keyOff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.play

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.EffectsListPlayer.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.EffectsListPlayer"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Turrets and Guns

### DetachedTurret.ModelBoundEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addNew", 
    "addNewToNode", 
    "destroy", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Turrets and Guns

### DetachedTurret.ModelBoundEffects.addNew

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelBoundEffects"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Turrets and Guns

### DetachedTurret.ModelBoundEffects.addNewToNode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelBoundEffects"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Turrets and Guns, XML and Game Configuration

### DetachedTurret.ModelBoundEffects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelBoundEffects"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Visual Effects, Turrets and Guns

### DetachedTurret.ModelBoundEffects.reattachTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelBoundEffects"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Turrets and Guns

### DetachedTurret.ModelBoundEffects.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelBoundEffects"
}

**Additional Topics:** Battle Modes and Scenarios, Visual Effects, Turrets and Guns

### DetachedTurret.ModelStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ModelsSetParams(skin, state, attachments)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attachments", 
    "skin", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ModelsSetParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ModelsSetParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams.attachments

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams.skin

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.ModelsSetParams.state

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.ModelsSetParams"
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Turrets and Guns

### DetachedTurret.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Turrets and Guns

### DetachedTurret.SoundStartParam

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SoundStartParam(name, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Sound and Audio, Turrets and Guns

### DetachedTurret.SoundStartParam._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Turrets and Guns

### DetachedTurret.SoundStartParam._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SoundStartParam object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Turrets and Guns

### DetachedTurret.SoundStartParam._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SoundStartParam object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Turrets and Guns

### DetachedTurret.SoundStartParam.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Turrets and Guns

### DetachedTurret.SoundStartParam.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.SoundStartParam"
}

**Additional Topics:** Sound and Audio, Turrets and Guns

### DetachedTurret.SpecialKeyPointNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "END", 
    "START", 
    "STATIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns

### DetachedTurret.SynchronousDetachment

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_SynchronousDetachment__updateVisibility", 
    "_canAcceptVehicle", 
    "_onCallbackTick", 
    "_onDirectTick", 
    "_onSearchProgress", 
    "_onTimedOutTick", 
    "needSynchronousDetachment", 
    "onEnterWorld", 
    "onInit", 
    "transferInputs"
  ], 
  "bases": [
    "DetachedTurret.VehicleEnterTimer"
  ]
}

**Additional Topics:** Client-Server Communication, Turrets and Guns

### DetachedTurret.SynchronousDetachment._SynchronousDetachment__updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Detection and Visibility, Turrets and Guns

### DetachedTurret.SynchronousDetachment._canAcceptVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns, Vehicles

### DetachedTurret.SynchronousDetachment._onCallbackTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling, Turrets and Guns

### DetachedTurret.SynchronousDetachment._onDirectTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Turrets and Guns

### DetachedTurret.SynchronousDetachment._onSearchProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratio)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns

### DetachedTurret.SynchronousDetachment._onTimedOutTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Turrets and Guns

### DetachedTurret.SynchronousDetachment.needSynchronousDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (turret)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns

### DetachedTurret.SynchronousDetachment.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns

### DetachedTurret.SynchronousDetachment.onInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Turrets and Guns

### DetachedTurret.SynchronousDetachment.transferInputs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle, turret)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.SynchronousDetachment"
}

**Additional Topics:** Client-Server Communication, Controls and Input, Turrets and Guns

### DetachedTurret.TankNodeNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles, XML and Game Configuration

### DetachedTurret.TankPartNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Turrets and Guns, Vehicles

### DetachedTurret.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.TankPartNames"
}

**Additional Topics:** Turrets and Guns, Vehicles, XML and Game Configuration

### DetachedTurret.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.TankPartNames"
}

**Additional Topics:** Turrets and Guns, Vehicles

### DetachedTurret.VEHICLE_HIT_EFFECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### DetachedTurret.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Visual Effects, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VehicleEnterTimer__onCallback", 
    "_VehicleEnterTimer__startCallback", 
    "_canAcceptVehicle", 
    "_onCallbackTick", 
    "_onDirectTick", 
    "_onSearchProgress", 
    "_onTimedOutTick", 
    "cancel", 
    "getVehicle", 
    "isRunning", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__onCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__startCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleEnterTimer._canAcceptVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer._onCallbackTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Client-Server Communication, Events and Handlers, Turrets and Guns

### DetachedTurret.VehicleEnterTimer._onDirectTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer._onSearchProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratio)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer._onTimedOutTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer.getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleEnterTimer.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleEnterTimer"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleStickers__addChildPartDamageSticker", 
    "_VehicleStickers__addDamageStickerGO", 
    "_VehicleStickers__addParametrizedDamageSticker", 
    "_VehicleStickers__delParametrizedDamageSticker", 
    "_VehicleStickers__getDamageStickerGoByNetworkId", 
    "_VehicleStickers__getInsigniaAttachNode", 
    "_VehicleStickers__getSlotGoByComponentIdx", 
    "_VehicleStickers__setAlpha", 
    "_VehicleStickers__setShow", 
    "_createComponentSlots", 
    "_createDebugStickerPacks", 
    "_createGunSlots", 
    "_createStickerPacks", 
    "_filterClanEmblems", 
    "_hasModelsSetClanSlots", 
    "_mtvm_original_createStickerPacks", 
    "addDamageSticker", 
    "alpha", 
    "attach", 
    "attachInsigniaReceiverStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detach", 
    "getCurrentInsigniaRank", 
    "getStickerPack", 
    "processPendingDamageStickers", 
    "setClanID", 
    "setInsigniaRank", 
    "show", 
    "unbindReceiver"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._VehicleStickers__addChildPartDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, data, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._VehicleStickers__addDamageStickerGO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (code, stickerID, data, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._VehicleStickers__addParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._VehicleStickers__delParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (code, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleStickers._VehicleStickers__getInsigniaAttachNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaType, isDamaged, compoundModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles, XML and Game Configuration

### DetachedTurret.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleStickers._VehicleStickers__setAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._VehicleStickers__setShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._createComponentSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, showEmblemsOnGun, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Entities and Components, User Interface, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleStickers._createDebugStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._createGunSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._createStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._filterClanEmblems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers._hasModelsSetClanSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicleDesc, modelsSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleStickers._mtvm_original_createStickerPacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleDesc, outfit, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isCompositionReady, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.alpha

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.attach

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.attachInsigniaReceiverStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclePart, modelLink, offsetToRootMatrix, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.bindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx, receiverId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.detach

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.getCurrentInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.getStickerPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.processPendingDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent, isCompositionReady)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Damage and Destruction, Platform and System Integration, Timers and Scheduling, Turrets and Guns

### DetachedTurret.VehicleStickers.setClanID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Clans and Team Play, Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.setInsigniaRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, insigniaRank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.show

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret.VehicleStickers.unbindReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret.VehicleStickers"
}

**Additional Topics:** Timers and Scheduling, Turrets and Guns, Vehicles

### DetachedTurret._HitEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "showHit"
  ], 
  "bases": [
    "helpers.bound_effects.ModelBoundEffects"
  ]
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._HitEffects.showHit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._HitEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._MIN_COLLISION_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Turrets and Guns, Vehicle Physics and Movement

### DetachedTurret._TurretDetachmentEffects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "State", 
    "_DROP_ENERGY_PARAM", 
    "_MAX_COLLISION_ENERGY", 
    "_MIN_COLLISION_ENERGY", 
    "_MIN_NORMALIZED_ENERGY", 
    "_TurretDetachmentEffects__EFFECT_NAMES", 
    "_TurretDetachmentEffects__normalizeEnergy", 
    "_TurretDetachmentEffects__playPullEffect", 
    "_TurretDetachmentEffects__stopPullEffects", 
    "_TurretDetachmentEffects__stopStateEffects", 
    "destroy", 
    "notifyAboutBeingPulled", 
    "notifyAboutCollision", 
    "playStateEffect", 
    "stopEffects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__normalizeEnergy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__playPullEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectMaterialIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopPullEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopStateEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects.notifyAboutBeingPulled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPulled, effectMaterialIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Events and Handlers, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects.notifyAboutCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, collisionPoint, effectMaterialIdx, groundEffect, underWater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Events and Handlers, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects.playStateEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._TurretDetachmentEffects.stopEffects

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DetachedTurret._TurretDetachmentEffects"
}

**Additional Topics:** Visual Effects, Turrets and Guns

### DetachedTurret._logger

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

**Additional Topics:** Logging and Diagnostics, Turrets and Guns

### DetachedTurret.calcSurfaceMaterialNearPoint

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering, Turrets and Guns

### DetachedTurret.getPartModelsFromDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesc, modelsSetParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Turrets and Guns

### DetachedTurret.prepareBattleOutfit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (outfitCD, vehicleDescriptor, vehicleId, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Turrets and Guns

### DetachedTurret.resolveShotPrefabEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Turrets and Guns

## Relationships

- DetachedTurret._TurretDetachmentEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects.stopEffects (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopStateEffects (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects.playStateEffect (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects.State (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__playPullEffect (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects.notifyAboutBeingPulled (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__normalizeEnergy (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects.notifyAboutCollision (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects._TurretDetachmentEffects__stopPullEffects (Runtime class dictionary)
- DetachedTurret._TurretDetachmentEffects - **DECLARES_METHOD** -> DetachedTurret._TurretDetachmentEffects.destroy (Runtime class dictionary)
- DetachedTurret._HitEffects - **INHERITS** -> helpers.bound_effects.ModelBoundEffects (Runtime class __bases__)
- DetachedTurret._HitEffects - **DECLARES_METHOD** -> DetachedTurret._HitEffects.showHit (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.ModelBoundEffects - **DECLARES_METHOD** -> DetachedTurret.ModelBoundEffects.reattachTo (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects - **DECLARES_METHOD** -> DetachedTurret.ModelBoundEffects.addNew (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects - **DECLARES_METHOD** -> DetachedTurret.ModelBoundEffects.destroy (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects - **DECLARES_METHOD** -> DetachedTurret.ModelBoundEffects.stop (Runtime class dictionary)
- DetachedTurret.ModelBoundEffects - **DECLARES_METHOD** -> DetachedTurret.ModelBoundEffects.addNewToNode (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.stopDetachmentEffects (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret._DetachedTurret__createAndAttachStickers (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.show (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.changeAppearanceVisibility (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.update (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret._DetachedTurret__prepareModelAssembler (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.set_isUnderWater (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret._DetachedTurret__checkIsBeingPulled (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.showDamageFromShot (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.isAlive (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.onStaticCollision (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.set_isCollidingWithWorld (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.drawEdge (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.onActivated (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.hide (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.prerequisites (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.onEnterWorld (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.playDetachmentEffects (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.reload (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.onLeaveWorld (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret.removeEdge (Runtime class dictionary)
- DetachedTurret.DetachedTurret - **DECLARES_METHOD** -> DetachedTurret.DetachedTurret._DetachedTurret__getModels (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__addChildPartDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.setClanID (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.processPendingDamageStickers (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._mtvm_original_createStickerPacks (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_PROPERTY** -> DetachedTurret.VehicleStickers.show (Runtime property descriptor)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__getInsigniaAttachNode (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.delDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._createGunSlots (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__setAlpha (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_PROPERTY** -> DetachedTurret.VehicleStickers.alpha (Runtime property descriptor)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.detach (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.getStickerPack (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__addDamageStickerGO (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.addDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._filterClanEmblems (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.bindReceiver (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._createDebugStickerPacks (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._createComponentSlots (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.unbindReceiver (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.getCurrentInsigniaRank (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.attach (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__delParametrizedDamageSticker (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._createStickerPacks (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.attachInsigniaReceiverStickers (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers.setInsigniaRank (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._hasModelsSetClanSlots (Runtime class dictionary)
- DetachedTurret.VehicleStickers - **DECLARES_METHOD** -> DetachedTurret.VehicleStickers._VehicleStickers__setShow (Runtime class dictionary)
- DetachedTurret - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- DetachedTurret - **IMPORTS** -> vehicle_systems.vehicle_composition (Runtime module namespace reference)
- DetachedTurret.SynchronousDetachment - **INHERITS** -> DetachedTurret.VehicleEnterTimer (Runtime class __bases__)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment._canAcceptVehicle (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment._onSearchProgress (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment._onTimedOutTick (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment.onEnterWorld (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment._onCallbackTick (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment._SynchronousDetachment__updateVisibility (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment.needSynchronousDetachment (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment.onInit (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment.transferInputs (Runtime class dictionary)
- DetachedTurret.SynchronousDetachment - **DECLARES_METHOD** -> DetachedTurret.SynchronousDetachment._onDirectTick (Runtime class dictionary)
- DetachedTurret.SpecialKeyPointNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.EffectsListPlayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer.reattachTo (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer.play (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer.clear (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer.stop (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_PROPERTY** -> DetachedTurret.EffectsListPlayer.effectsList (Runtime property descriptor)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_METHOD** -> DetachedTurret.EffectsListPlayer.keyOff (Runtime class dictionary)
- DetachedTurret.EffectsListPlayer - **DECLARES_PROPERTY** -> DetachedTurret.EffectsListPlayer.isPlaying (Runtime property descriptor)
- DetachedTurret.TankNodeNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- DetachedTurret.DamageFromShotDecoder - **DECLARES_METHOD** -> DetachedTurret.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- DetachedTurret - **IMPORTS** -> Math (Runtime module namespace reference)
- DetachedTurret.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> DetachedTurret.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- DetachedTurret - **IMPORTS** -> cgf_modules.game_events (Runtime module namespace reference)
- DetachedTurret - **IMPORTS** -> logging (Runtime module namespace reference)
- DetachedTurret.ModelStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.ModelsSetParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- DetachedTurret.ModelsSetParams - **DECLARES_METHOD** -> DetachedTurret.ModelsSetParams._make (Runtime class dictionary)
- DetachedTurret.ModelsSetParams - **DECLARES_METHOD** -> DetachedTurret.ModelsSetParams._replace (Runtime class dictionary)
- DetachedTurret.ModelsSetParams - **DECLARES_PROPERTY** -> DetachedTurret.ModelsSetParams.state (Runtime property descriptor)
- DetachedTurret.ModelsSetParams - **DECLARES_METHOD** -> DetachedTurret.ModelsSetParams._asdict (Runtime class dictionary)
- DetachedTurret.ModelsSetParams - **DECLARES_PROPERTY** -> DetachedTurret.ModelsSetParams.skin (Runtime property descriptor)
- DetachedTurret.ModelsSetParams - **DECLARES_PROPERTY** -> DetachedTurret.ModelsSetParams.attachments (Runtime property descriptor)
- DetachedTurret - **IMPORTS** -> math_utils (Runtime module namespace reference)
- DetachedTurret - **IMPORTS** -> CGF (Runtime module namespace reference)
- DetachedTurret - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- DetachedTurret.ColliderTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.ArmorHitPlacement - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- DetachedTurret.ArmorHitPlacement - **DECLARES_PROPERTY** -> DetachedTurret.ArmorHitPlacement.name (Runtime property descriptor)
- DetachedTurret.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- DetachedTurret.SoundStartParam - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- DetachedTurret.SoundStartParam - **DECLARES_PROPERTY** -> DetachedTurret.SoundStartParam.name (Runtime property descriptor)
- DetachedTurret.SoundStartParam - **DECLARES_METHOD** -> DetachedTurret.SoundStartParam._make (Runtime class dictionary)
- DetachedTurret.SoundStartParam - **DECLARES_PROPERTY** -> DetachedTurret.SoundStartParam.value (Runtime property descriptor)
- DetachedTurret.SoundStartParam - **DECLARES_METHOD** -> DetachedTurret.SoundStartParam._replace (Runtime class dictionary)
- DetachedTurret.SoundStartParam - **DECLARES_METHOD** -> DetachedTurret.SoundStartParam._asdict (Runtime class dictionary)
- DetachedTurret - **IMPORTS** -> typing (Runtime module namespace reference)
- DetachedTurret.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.TankPartNames - **DECLARES_METHOD** -> DetachedTurret.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- DetachedTurret.TankPartNames - **DECLARES_METHOD** -> DetachedTurret.TankPartNames.getIdx (Runtime class dictionary)
- DetachedTurret - **IMPORTS** -> material_kinds (Runtime module namespace reference)
- DetachedTurret - **IMPORTS** -> GenericComponents (Runtime module namespace reference)
- DetachedTurret.VehicleEnterTimer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._canAcceptVehicle (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_PROPERTY** -> DetachedTurret.VehicleEnterTimer.isRunning (Runtime property descriptor)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._onTimedOutTick (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__startCallback (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._onDirectTick (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._onCallbackTick (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer.getVehicle (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer.cancel (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._onSearchProgress (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer.start (Runtime class dictionary)
- DetachedTurret.VehicleEnterTimer - **DECLARES_METHOD** -> DetachedTurret.VehicleEnterTimer._VehicleEnterTimer__onCallback (Runtime class dictionary)
- DetachedTurret - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- DetachedTurret.DetachedTurretSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- DetachedTurret.DetachedTurretSystem - **DECLARES_METHOD** -> DetachedTurret.DetachedTurretSystem.commonUpdate (Runtime class dictionary)
- DetachedTurret.DetachedTurretSystem - **DECLARES_METHOD** -> DetachedTurret.DetachedTurretSystem.periodUpdate (Runtime class dictionary)