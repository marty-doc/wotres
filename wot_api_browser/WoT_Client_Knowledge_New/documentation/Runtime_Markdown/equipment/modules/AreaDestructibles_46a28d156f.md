# AreaDestructibles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/AreaDestructibles
- **Objects:** 103
- **Updated:** 2026-12-02 10:56:35

## Objects

### AreaDestructibles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AreaDestructibles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "COLOR_RED", 
    "COLOR_WHITE", 
    "ClientDestructiblesCache", 
    "DESTRUCTIBLE_MATKIND", 
    "DestructiblesCache", 
    "DestructiblesManager", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "LaunchEffectArgs", 
    "Math", 
    "WWISE", 
    "_DestructiblesAnimator", 
    "_MAX_PITCH_TO_CHECK_TERRAIN", 
    "_SHOT_EXPLOSION_SYNC_TIMEOUT", 
    "_TREE_EFFECTS_SCALE_RATIO", 
    "_encodeModule", 
    "_extractEffectLists", 
    "_fallCollideCallback", 
    "_getOrCreateFashion", 
    "_getOrCreateStaticHavokFashion", 
    "_printErrDescNotAvailable", 
    "absolute_import", 
    "clear", 
    "division", 
    "g_cache", 
    "g_destructiblesAnimator", 
    "g_destructiblesManager", 
    "init", 
    "isPlayerAccount", 
    "listvalues", 
    "math", 
    "namedtuple", 
    "partial", 
    "pdc", 
    "perf_counter", 
    "physics_shared", 
    "random", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### AreaDestructibles.AreaDestructibles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_AreaDestructibles__applyDestroyedFragiles", 
    "_AreaDestructibles__applyDestroyedModules", 
    "_AreaDestructibles__applyDestructibleDestroy", 
    "_AreaDestructibles__applyFallenColumns", 
    "_AreaDestructibles__applyFallenTrees", 
    "isDestructibleBroken", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "setPause", 
    "set_destroyedFragiles", 
    "set_destroyedModules", 
    "set_fallenColumns", 
    "set_fallenTrees"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedFragiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNeedAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNeedAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestructibleDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNeedAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenTrees

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isNeedAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles.isDestructibleBroken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles.set_destroyedFragiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.AreaDestructibles.set_destroyedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.AreaDestructibles.set_fallenColumns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.AreaDestructibles.set_fallenTrees

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.AreaDestructibles"
}

### AreaDestructibles.ClientDestructiblesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getDestructibleDesc"
  ], 
  "bases": [
    "DestructiblesCache.DestructiblesCache"
  ]
}

**Additional Topics:** Client-Server Communication

### AreaDestructibles.ClientDestructiblesCache.getDestructibleDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, chunkID, destrIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.ClientDestructiblesCache"
}

**Additional Topics:** Client-Server Communication

### AreaDestructibles.DESTRUCTIBLE_MATKIND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DAMAGED_MAX", 
    "DAMAGED_MIN", 
    "MAX", 
    "MIN", 
    "NORMAL_MAX", 
    "NORMAL_MIN"
  ], 
  "bases": []
}

### AreaDestructibles.DestructiblesManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_DestructiblesManager__delayedHavokExplosion", 
    "_DestructiblesManager__destroyDestructible", 
    "_DestructiblesManager__destroyFragile", 
    "_DestructiblesManager__destroyModule", 
    "_DestructiblesManager__dropDestructible", 
    "_DestructiblesManager__getDestrInitialMatrix", 
    "_DestructiblesManager__getEffectParams", 
    "_DestructiblesManager__launchEffect", 
    "_DestructiblesManager__launchFallEffect", 
    "_DestructiblesManager__launchTreeFallEffect", 
    "_DestructiblesManager__logErrorTooMuchDestructibles", 
    "_DestructiblesManager__onResourceLoad", 
    "_DestructiblesManager__pickPrefferedTiltAngle", 
    "_DestructiblesManager__playModuleDestructionAnimation", 
    "_DestructiblesManager__reduceExplosionCacheByTimeout", 
    "_DestructiblesManager__setFragileDestroyed", 
    "_DestructiblesManager__setModuleDestroyed", 
    "_DestructiblesManager__startLifetimeEffect", 
    "_DestructiblesManager__stopLifetimeEffect", 
    "_DestructiblesManager__touchDown", 
    "_DestructiblesManager__touchDownWithEffect", 
    "_addController", 
    "_delController", 
    "clear", 
    "getController", 
    "getSpaceID", 
    "isChunkLoaded", 
    "onAfterReplayTimeWarp", 
    "onBeforeReplayTimeWarp", 
    "onChunkLoad", 
    "onChunkLoose", 
    "onPlayModuleDestructionAnimation", 
    "onProjectileExploded", 
    "orderDestructibleDestroy", 
    "setPause", 
    "startSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__delayedHavokExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, explosionInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyDestructible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, dmgType, destData, isNeedAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyFragile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, isNeedAnimation, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, matKind, isNeedAnimation, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.DestructiblesManager._DestructiblesManager__dropDestructible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, dmgType, fallDirYaw, pitchConstr, fallSpeed, isAnimate, obstacleCollisionFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__getDestrInitialMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__getEffectParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._DestructiblesManager__launchEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._DestructiblesManager__launchFallEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, effectType, fallDirYaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._DestructiblesManager__launchTreeFallEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._DestructiblesManager__logErrorTooMuchDestructibles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__onResourceLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, chunkID, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Resources and Configuration

### AreaDestructibles.DestructiblesManager._DestructiblesManager__pickPrefferedTiltAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, hitDirYaw, desc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__playModuleDestructionAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectArgs, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Animation, Damage and Destruction

### AreaDestructibles.DestructiblesManager._DestructiblesManager__reduceExplosionCacheByTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### AreaDestructibles.DestructiblesManager._DestructiblesManager__setFragileDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, chunkID, destrIndex, isNeedAnimation, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.DestructiblesManager._DestructiblesManager__setModuleDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID, chunkID, destrIndex, moduleIndex, isNeedAnimation, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.DestructiblesManager._DestructiblesManager__startLifetimeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, moduleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._DestructiblesManager__stopLifetimeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, moduleKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, isNeedAnimation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDownWithEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, fallDirYaw, touchEffect, breakEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.DestructiblesManager._addController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Entities and Components

### AreaDestructibles.DestructiblesManager._delController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Entities and Components

### AreaDestructibles.DestructiblesManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Entities and Components

### AreaDestructibles.DestructiblesManager.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** BigWorld Engine

### AreaDestructibles.DestructiblesManager.isChunkLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager.onAfterReplayTimeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Replays and Battle Recording

### AreaDestructibles.DestructiblesManager.onBeforeReplayTimeWarp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Replays and Battle Recording

### AreaDestructibles.DestructiblesManager.onChunkLoad

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, numDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager.onChunkLoose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager.onPlayModuleDestructionAnimation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, destrIndex, moduleIndex, isShotDamage, isHavokSpawnedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Animation, Damage and Destruction

### AreaDestructibles.DestructiblesManager.onProjectileExploded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitParams, damagedDestructibles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Ballistics and Shells

### AreaDestructibles.DestructiblesManager.orderDestructibleDestroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

**Additional Topics:** Damage and Destruction

### AreaDestructibles.DestructiblesManager.setPause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.DestructiblesManager.startSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### AreaDestructibles.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.LaunchEffectArgs

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LaunchEffectArgs(chunkID, destrIndex, moduleIndex, destrType, effectType, effectCategory, effectName, isHavokSpawnedDestructibles, pos, dir, scale)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chunkID", 
    "destrIndex", 
    "destrType", 
    "dir", 
    "effectCategory", 
    "effectName", 
    "effectType", 
    "isHavokSpawnedDestructibles", 
    "moduleIndex", 
    "pos", 
    "scale"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LaunchEffectArgs object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LaunchEffectArgs object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.chunkID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.destrIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.destrType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.dir

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.effectCategory

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.effectName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.effectType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.isHavokSpawnedDestructibles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.moduleIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.pos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles.LaunchEffectArgs.scale

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaDestructibles.LaunchEffectArgs"
}

**Additional Topics:** Visual Effects

### AreaDestructibles._DestructiblesAnimator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_DestructiblesAnimator__FALL_ATOM", 
    "_DestructiblesAnimator__FALL_TREE", 
    "_DestructiblesAnimator__INIT_SPEED_NORMALISER", 
    "_DestructiblesAnimator__MAX_PHYS_UPDATE_DELAY", 
    "_DestructiblesAnimator__MAX_SIMULATION_DURATION", 
    "_DestructiblesAnimator__STOP_SIMULATION_EPSILON", 
    "_DestructiblesAnimator__UPDATE_INTERVAL", 
    "_DestructiblesAnimator__moveBody", 
    "_DestructiblesAnimator__positionBodyModel", 
    "_DestructiblesAnimator__startUpdate", 
    "_DestructiblesAnimator__stopUpdate", 
    "_DestructiblesAnimator__update", 
    "_DestructiblesAnimator__updateCallback", 
    "clear", 
    "showFall", 
    "showFallTree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__moveBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, body, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__positionBodyModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation, Battle Modes and Scenarios

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__startUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__stopUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__updateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation, Client-Server Communication, Events and Handlers

### AreaDestructibles._DestructiblesAnimator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator.showFall

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._DestructiblesAnimator.showFallTree

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles._MAX_PITCH_TO_CHECK_TERRAIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0471975512

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Maps and Environment

### AreaDestructibles._SHOT_EXPLOSION_SYNC_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Timers and Scheduling

### AreaDestructibles._TREE_EFFECTS_SCALE_RATIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Visual Effects

### AreaDestructibles._encodeModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chunkID, structureIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles._extractEffectLists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (desc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### AreaDestructibles._fallCollideCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (curItemIndex, curChunkID, matKind, collFlags, itemIndex, chunkID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Events and Handlers

### AreaDestructibles._getOrCreateFashion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, chunkID, destrIndex, enableHavok)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles._getOrCreateStaticHavokFashion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, chunkID, destrIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles._printErrDescNotAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, chunkID, destrIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.clear

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.g_destructiblesAnimator

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_DestructiblesAnimator__updateCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_DestructiblesAnimator__isUpdating", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_DestructiblesAnimator__bodies", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "AreaDestructibles._DestructiblesAnimator"
}

**Additional Topics:** Animation

### AreaDestructibles.g_destructiblesManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "_DestructiblesManager__savedLoadedChunkIDs", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_DestructiblesManager__loadedChunkIDs", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__spaceID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DestructiblesManager__damagedModules", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_DestructiblesManager__explodedDestructibles", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_DestructiblesManager__destructiblesWaitDestroy", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "forceNoAnimation", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_DestructiblesManager__lifetimeEffects", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__ctrls", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__effectsResourceRefs", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__savedSpaceID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_DestructiblesManager__structuresEffects", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__destrInitialMatrices", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DestructiblesManager__projectileExplosions", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_DestructiblesManager__isPaused", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "AreaDestructibles.DestructiblesManager"
}

### AreaDestructibles.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### AreaDestructibles.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaDestructibles.perf_counter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clock() -> floating point number

Return the CPU time or real time since the start of the process or since
the first call to clock().  This has as much precision as the system
records.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Statistics and Analytics, Client-Server Communication

### AreaDestructibles.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### AreaDestructibles.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### AreaDestructibles.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- AreaDestructibles - **IMPORTS** -> random (Runtime module namespace reference)
- AreaDestructibles.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaDestructibles.AreaDestructibles - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.set_fallenColumns (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.onEnterWorld (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedFragiles (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenTrees (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.setPause (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.isDestructibleBroken (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestructibleDestroy (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.onLeaveWorld (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.set_destroyedFragiles (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles._AreaDestructibles__applyDestroyedModules (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles._AreaDestructibles__applyFallenColumns (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.set_fallenTrees (Runtime class dictionary)
- AreaDestructibles.AreaDestructibles - **DECLARES_METHOD** -> AreaDestructibles.AreaDestructibles.set_destroyedModules (Runtime class dictionary)
- AreaDestructibles.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaDestructibles - **IMPORTS** -> DestructiblesCache (Runtime module namespace reference)
- AreaDestructibles.DestructiblesManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.onBeforeReplayTimeWarp (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._addController (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__getDestrInitialMatrix (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__launchTreeFallEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.setPause (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__stopLifetimeEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.getController (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__playModuleDestructionAnimation (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyFragile (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__launchFallEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.onChunkLoose (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__pickPrefferedTiltAngle (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyDestructible (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__setFragileDestroyed (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.orderDestructibleDestroy (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__reduceExplosionCacheByTimeout (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__delayedHavokExplosion (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDown (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__onResourceLoad (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__dropDestructible (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__startLifetimeEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__getEffectParams (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.onChunkLoad (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__launchEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.onPlayModuleDestructionAnimation (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__setModuleDestroyed (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.isChunkLoaded (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._delController (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.onAfterReplayTimeWarp (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__touchDownWithEffect (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.clear (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.startSpace (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.getSpaceID (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__destroyModule (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager.onProjectileExploded (Runtime class dictionary)
- AreaDestructibles.DestructiblesManager - **DECLARES_METHOD** -> AreaDestructibles.DestructiblesManager._DestructiblesManager__logErrorTooMuchDestructibles (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__stopUpdate (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__updateCallback (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__moveBody (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__startUpdate (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__update (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator._DestructiblesAnimator__positionBodyModel (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator.showFallTree (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator.showFall (Runtime class dictionary)
- AreaDestructibles._DestructiblesAnimator - **DECLARES_METHOD** -> AreaDestructibles._DestructiblesAnimator.clear (Runtime class dictionary)
- AreaDestructibles - **IMPORTS** -> physics_shared (Runtime module namespace reference)
- AreaDestructibles - **IMPORTS** -> Math (Runtime module namespace reference)
- AreaDestructibles.LaunchEffectArgs - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.moduleIndex (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.destrIndex (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.pos (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_METHOD** -> AreaDestructibles.LaunchEffectArgs._replace (Runtime class dictionary)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.effectName (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.scale (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.effectCategory (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.effectType (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.isHavokSpawnedDestructibles (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.destrType (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.chunkID (Runtime property descriptor)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_METHOD** -> AreaDestructibles.LaunchEffectArgs._make (Runtime class dictionary)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_METHOD** -> AreaDestructibles.LaunchEffectArgs._asdict (Runtime class dictionary)
- AreaDestructibles.LaunchEffectArgs - **DECLARES_PROPERTY** -> AreaDestructibles.LaunchEffectArgs.dir (Runtime property descriptor)
- AreaDestructibles - **EXPOSES_RUNTIME_INSTANCE** -> AreaDestructibles._DestructiblesAnimator (Instance found in module global namespace)
- AreaDestructibles - **EXPOSES_RUNTIME_INSTANCE** -> AreaDestructibles.DestructiblesManager (Instance found in module global namespace)
- AreaDestructibles - **IMPORTS** -> math (Runtime module namespace reference)
- AreaDestructibles.ClientDestructiblesCache - **INHERITS** -> DestructiblesCache.DestructiblesCache (Runtime class __bases__)
- AreaDestructibles.ClientDestructiblesCache - **DECLARES_METHOD** -> AreaDestructibles.ClientDestructiblesCache.getDestructibleDesc (Runtime class dictionary)
- AreaDestructibles - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)
- AreaDestructibles - **IMPORTS** -> WWISE (Runtime module namespace reference)
- AreaDestructibles - **IMPORTS** -> BigWorld (Runtime module namespace reference)