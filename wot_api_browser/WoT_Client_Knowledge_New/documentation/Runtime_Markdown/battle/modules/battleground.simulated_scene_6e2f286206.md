# battleground.simulated_scene

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground.simulated_scene
- **Objects:** 207
- **Updated:** 2026-12-02 10:57:50

## Objects

### battleground.simulated_scene

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/simulated_scene.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "ANIMATION_DURATION_BEFORE_SHOT", 
    "ANIMATION_REAL_TIME_DURATION", 
    "AreaDestructibles", 
    "BigWorld", 
    "CGF", 
    "CallbackPauseManager", 
    "CombatEquipmentManager", 
    "DATA_POINTS_AMOUNT", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DamageFromShotDecoder", 
    "EffectsController", 
    "Event", 
    "GunInstallationSlot", 
    "IMapActivities", 
    "Math", 
    "PostEffectSettings", 
    "SHELL_TYPES", 
    "Sequence", 
    "SequencePauseComponent", 
    "SequenceSnapshotComponent", 
    "SimulatedScene", 
    "SimulatedVehicle", 
    "SimulatedVehicleType", 
    "SimulationAnimator", 
    "SimulationMovementData", 
    "SimulationMovementTracker", 
    "StateSwitcherComponent", 
    "TankPartNames", 
    "TimeDeltaMeter", 
    "VEHICLE_CLASS_NAME", 
    "VehicleSequenceParamsAttachedComponent", 
    "_ANIMATION_DISTANCE_UPPER_LIMIT", 
    "_ANIMATION_EASING_CURVE", 
    "_GAMEPLAY_ENTITIES_TO_HIDE", 
    "_SimulationTimeScale", 
    "_calculateWorldHitPoint", 
    "_logger", 
    "_updateDynAttachments", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "division", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "noexcept", 
    "postLowChargeShotInitialEvent", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.ANIMATION_DURATION_BEFORE_SHOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.ANIMATION_REAL_TIME_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.CallbackPauseManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CallbackPauseManager.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CallbackPauseManager.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.simulated_scene.CallbackPauseManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CallbackPauseManager.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Timers and Scheduling

### battleground.simulated_scene.CallbackPauseManager.pauseCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CallbackPauseManager.resumeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CallbackPauseManager.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CallbackPauseManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.CombatEquipmentManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bombsCnt, areaWidth, areaLength)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Damage and Destruction, Timers and Scheduling

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eq, pos, direction, time, areaUID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Events and Handlers, Battle Interface and HUD

### battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.createEquipmentSelectedArea

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.lastSmokeInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Visual Effects

### battleground.simulated_scene.CombatEquipmentManager.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.onSmoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smokeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Visual Effects

### battleground.simulated_scene.CombatEquipmentManager.setEquipmentApplicationPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, point, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.setVFXVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.showCarpetBombing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, pos, direction, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.showHittingArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipmentID, pos, direction, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.testArtyStrike

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.CombatEquipmentManager.updatePlaneTrajectory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, planeTrajectory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.CombatEquipmentManager"
}

**Additional Topics:** Equipment and Consumables, Ballistics and Shells

### battleground.simulated_scene.DATA_POINTS_AMOUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.DEFAULT_GUN_INSTALLATION_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder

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

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### battleground.simulated_scene.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Networking and Protocols

### battleground.simulated_scene.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Networking and Protocols

### battleground.simulated_scene.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### battleground.simulated_scene.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.EffectsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsController__getLoadCallback", 
    "_EffectsController__removeEdgeDrawer", 
    "_EffectsController__removeGameObjects", 
    "_EffectsController__setTransformToGameObject", 
    "_EffectsController__spawnExplosionSphere", 
    "_EffectsController__spawnHitCone", 
    "_EffectsController__spawnImpactPoint", 
    "_EffectsController__spawnImpactZone", 
    "_EffectsController__spawnShellTrajectory", 
    "_EffectsController__spawnSpacedArmorImpactPoint", 
    "_EffectsController__spawnSpacedArmorLine", 
    "destroy", 
    "displayKillCamEffects", 
    "hideEdges"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__getLoadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Client-Server Communication, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__removeEdgeDrawer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__removeGameObjects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__setTransformToGameObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (pending, queue, scale, rotationYPR, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__spawnExplosionSphere

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__spawnHitCone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition, originPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__spawnImpactPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__spawnImpactZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, segments, vehicleAppearance, maxComponentIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Maps and Environment

### battleground.simulated_scene.EffectsController._EffectsController__spawnShellTrajectory

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Ballistics and Shells, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorImpactPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Armor and Protection, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, originPosition, hitPosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Armor and Protection, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController.displayKillCamEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleAppearance, maxComponentIndex, hasProjectilePierced, hasNonPiercedDamage, isSPG, isSpotted, isShellHE, explosionRadius, trajectoryPoints, segments, impactPoint, isRicochet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.EffectsController.hideEdges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.EffectsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot.getPartSlotNameByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot.getSlotPrefabs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot.isMainInstallation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot.isMainInstallationIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, installationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot.objectSlots

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.GunInstallationSlot.partSlotName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.GunInstallationSlot"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.IMapActivities

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.IMapActivities.generateOfflineActivities

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.IMapActivities.setPauseVisuals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.IMapActivities.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.IMapActivities.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.IMapActivities"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.PostEffectSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PostEffectSettings(contrast, saturation, vignette)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "contrast", 
    "saturation", 
    "vignette"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.PostEffectSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.PostEffectSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PostEffectSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.PostEffectSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PostEffectSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.PostEffectSettings.contrast

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.PostEffectSettings.saturation

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.PostEffectSettings.vignette

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.PostEffectSettings"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battleground.simulated_scene.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.State

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  Stopped

  Paused

  Running

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.activeLayerIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.activeLayerName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.addPauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.addStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.addStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.getDurationByLayerName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### battleground.simulated_scene.Sequence.layerNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.pause

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pause(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.removePauseReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.removeStartReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.removeStopReaction

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.requestLayerChange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.requestLayerChangeByName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.requestTime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestTime(self: GenericComponents.Sequence, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.speed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.Sequence.start

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

start(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.stop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

stop(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.syncSubSequences

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

syncSubSequences(self: GenericComponents.Sequence) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.Sequence.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.Sequence.transition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.Sequence"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SequencePauseComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.SequenceSnapshotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.SimulatedScene

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_PostEffectsManager", 
    "_SimulatedScene__createSimulatedVehicle", 
    "_SimulatedScene__createSimulatedVehicles", 
    "_SimulatedScene__getMechanicsInfo", 
    "_SimulatedScene__getTurretAndGunLimits", 
    "_SimulatedScene__hideGameplayEntities", 
    "_SimulatedScene__isAttackerSPG", 
    "_SimulatedScene__isVehicleAnimationInProgress", 
    "_SimulatedScene__onAnimatorFinished", 
    "_SimulatedScene__onSimulatedSceneEnded", 
    "_SimulatedScene__pauseParticlesAndEffects", 
    "_SimulatedScene__pauseSequences", 
    "_SimulatedScene__prepareAnimations", 
    "_SimulatedScene__showGameplayEntities", 
    "_SimulatedScene__simulatedVehiclesAppearanceReady", 
    "_SimulatedScene__truncateMovementData", 
    "create", 
    "destroy", 
    "disableScene", 
    "displayEffects", 
    "enableScene", 
    "getMovementData", 
    "hideEdgeEffects", 
    "pauseOrResumeAnimations", 
    "saveKillSnapshot", 
    "setPendingShotID", 
    "simulatedKillerID", 
    "simulatedVictimID", 
    "startAnimations", 
    "updateParticlesTimeScale", 
    "updateVehicleEntities", 
    "vehicleLoaded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._PostEffectsManager

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulatedScene._SimulatedScene__getMechanicsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simVehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__getTurretAndGunLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, simVeh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### battleground.simulated_scene.SimulatedScene._SimulatedScene__hideGameplayEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__isAttackerSPG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Animation, Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulatedScene._SimulatedScene__onAnimatorFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__onSimulatedSceneEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseParticlesAndEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseSequences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPaused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__prepareAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__showGameplayEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulatedScene._SimulatedScene__truncateMovementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDataT0, movementDataT1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulatedScene.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.disableScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.displayEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.enableScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawSimulationData, trajectoryPoints, killerIsSpotted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.getMovementData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulatedScene.hideEdgeEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.pauseOrResumeAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.saveKillSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.setPendingShotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.simulatedKillerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.simulatedVictimID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.startAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.updateParticlesTimeScale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battleground.simulated_scene.SimulatedScene.updateVehicleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulatedScene.vehicleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulatedScene"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulatedVehicleType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ATTACKER", 
    "PLAYER", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulationAnimator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_SimulationAnimator__TIME_SCALE", 
    "_SimulationAnimator__initSection", 
    "_SimulationAnimator__onFinish", 
    "_SimulationAnimator__setVehiclePosition", 
    "_SimulationAnimator__startSection", 
    "_SimulationAnimator__stopTick", 
    "_SimulationAnimator__updateTrackAndWheelScroll", 
    "destroy", 
    "finish", 
    "isInProcess", 
    "pause", 
    "reset", 
    "setTimeScale", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackPauseManager", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__initSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__onFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__setVehiclePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, direction, turretYaw, gunPitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Vehicles

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__startSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, p0, p1, r0, r1, tY0, tY1, gP0, gP1, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__stopTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Timers and Scheduling

### battleground.simulated_scene.SimulationAnimator._SimulationAnimator__updateTrackAndWheelScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftScroll, rightScroll)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationAnimator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.finish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Platform and System Integration

### battleground.simulated_scene.SimulationAnimator.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInPause)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.setTimeScale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, movementData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene.SimulationAnimator.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationAnimator"
}

**Additional Topics:** Animation, Equipment and Consumables, Timers and Scheduling

### battleground.simulated_scene.SimulationMovementData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SimulationMovementData(duration, position, direction, turretYaw, gunPitch, trackState)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "direction", 
    "duration", 
    "gunPitch", 
    "position", 
    "trackState", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Turrets and Guns

### battleground.simulated_scene.SimulationMovementData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SimulationMovementData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SimulationMovementData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData.direction

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData.duration

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementData.trackState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementData.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.simulated_scene.SimulationMovementData"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns, Vehicle Physics and Movement

### battleground.simulated_scene.SimulationMovementTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_SimulationMovementTracker__MAX_TIME_TILL_DEATH", 
    "_SimulationMovementTracker__PENDING_SHOT_ID", 
    "_SimulationMovementTracker__cleanupSnapshots", 
    "_SimulationMovementTracker__getGunAngles", 
    "_SimulationMovementTracker__makeSnapshotID", 
    "_SimulationMovementTracker__onArenaPeriodChange", 
    "_SimulationMovementTracker__onTracerReceived", 
    "_SimulationMovementTracker__tick", 
    "clearSnapshot", 
    "create", 
    "destroy", 
    "getData", 
    "getSnapshot", 
    "saveSnapshot", 
    "setPendingShotID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__getGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (veh)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (shotID, isKill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Visual Effects, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables, Timers and Scheduling

### battleground.simulated_scene.SimulationMovementTracker.clearSnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Damage and Destruction, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.getSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID, isKill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.saveSnapshot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.setPendingShotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.SimulationMovementTracker.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.SimulationMovementTracker"
}

**Additional Topics:** Vehicle Physics and Movement, Equipment and Consumables

### battleground.simulated_scene.StateSwitcherComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.StateSwitcherComponent.getState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getState(self: GenericComponents.StateSwitcherComponent) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.StateSwitcherComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.StateSwitcherComponent.requestState

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.StateSwitcherComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### battleground.simulated_scene.TankPartNames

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

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.TankPartNames.getActualNodeNameByPartName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### battleground.simulated_scene.TankPartNames.getIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.TankPartNames"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.TimeDeltaMeter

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

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battleground.simulated_scene.TimeDeltaMeter"
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battleground.simulated_scene.VehicleSequenceParamsAttachedComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### battleground.simulated_scene._ANIMATION_DISTANCE_UPPER_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene._ANIMATION_EASING_CURVE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables

### battleground.simulated_scene._SimulationTimeScale

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PAUSED", 
    "REAL_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene._calculateWorldHitPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, segments)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battleground.simulated_scene._updateDynAttachments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (simulatedVehicle, dynAttachmentInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battleground.simulated_scene.postLowChargeShotInitialEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (visualState, spaceID, vehicleID, slotName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### battleground.simulated_scene.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battleground.simulated_scene.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battleground.simulated_scene.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.TimeDeltaMeter - **DECLARES_METHOD** -> battleground.simulated_scene.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_PROPERTY** -> battleground.simulated_scene.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager.handleKey (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- battleground.simulated_scene.CombatEquipmentManager - **DECLARES_METHOD** -> battleground.simulated_scene.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- battleground.simulated_scene - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- battleground.simulated_scene.SimulationMovementTracker - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onArenaPeriodChange (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.setPendingShotID (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.stop (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__cleanupSnapshots (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__makeSnapshotID (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.getSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__onTracerReceived (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.clearSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.create (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.saveSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__tick (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.start (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker._SimulationMovementTracker__getGunAngles (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.destroy (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementTracker - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementTracker.getData (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- battleground.simulated_scene.DamageFromShotDecoder - **DECLARES_METHOD** -> battleground.simulated_scene.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- battleground.simulated_scene - **IMPORTS** -> Math (Runtime module namespace reference)
- battleground.simulated_scene.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.SimulationMovementData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulationMovementData.gunPitch (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementData._make (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulationMovementData.direction (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementData._replace (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulationMovementData.trackState (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationMovementData._asdict (Runtime class dictionary)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulationMovementData.duration (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulationMovementData.turretYaw (Runtime property descriptor)
- battleground.simulated_scene.SimulationMovementData - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulationMovementData.position (Runtime property descriptor)
- battleground.simulated_scene.CallbackPauseManager - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.delayCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.destroy (Runtime class dictionary)
- battleground.simulated_scene.CallbackPauseManager - **DECLARES_METHOD** -> battleground.simulated_scene.CallbackPauseManager.stopCallback (Runtime class dictionary)
- battleground.simulated_scene - **IMPORTS** -> CGF (Runtime module namespace reference)
- battleground.simulated_scene.SimulatedScene - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.disableScene (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseSequences (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.vehicleLoaded (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__showGameplayEntities (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.create (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._PostEffectsManager (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__getTurretAndGunLimits (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__hideGameplayEntities (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulatedScene.simulatedKillerID (Runtime property descriptor)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.pauseOrResumeAnimations (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.hideEdgeEffects (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.destroy (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_PROPERTY** -> battleground.simulated_scene.SimulatedScene.simulatedVictimID (Runtime property descriptor)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.getMovementData (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__getMechanicsInfo (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__isAttackerSPG (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.updateVehicleEntities (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.displayEffects (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__truncateMovementData (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.setPendingShotID (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.enableScene (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.saveKillSnapshot (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicles (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__onSimulatedSceneEnded (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.startAnimations (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene.updateParticlesTimeScale (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__prepareAnimations (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__onAnimatorFinished (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__pauseParticlesAndEffects (Runtime class dictionary)
- battleground.simulated_scene.SimulatedScene - **DECLARES_METHOD** -> battleground.simulated_scene.SimulatedScene._SimulatedScene__createSimulatedVehicle (Runtime class dictionary)
- battleground.simulated_scene - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- battleground.simulated_scene - **IMPORTS** -> typing (Runtime module namespace reference)
- battleground.simulated_scene.TankPartNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.TankPartNames - **DECLARES_METHOD** -> battleground.simulated_scene.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- battleground.simulated_scene.TankPartNames - **DECLARES_METHOD** -> battleground.simulated_scene.TankPartNames.getIdx (Runtime class dictionary)
- battleground.simulated_scene._SimulationTimeScale - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene - **IMPORTS** -> math (Runtime module namespace reference)
- battleground.simulated_scene - **IMPORTS** -> SimulatedVehicle (Runtime module namespace reference)
- battleground.simulated_scene.StateSwitcherComponent - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- battleground.simulated_scene.StateSwitcherComponent - **DECLARES_METHOD** -> battleground.simulated_scene.StateSwitcherComponent.getState (Runtime class dictionary)
- battleground.simulated_scene.StateSwitcherComponent - **DECLARES_METHOD** -> battleground.simulated_scene.StateSwitcherComponent.requestState (Runtime class dictionary)
- battleground.simulated_scene - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- battleground.simulated_scene.SequencePauseComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.PostEffectSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battleground.simulated_scene.PostEffectSettings - **DECLARES_METHOD** -> battleground.simulated_scene.PostEffectSettings._make (Runtime class dictionary)
- battleground.simulated_scene.PostEffectSettings - **DECLARES_PROPERTY** -> battleground.simulated_scene.PostEffectSettings.saturation (Runtime property descriptor)
- battleground.simulated_scene.PostEffectSettings - **DECLARES_PROPERTY** -> battleground.simulated_scene.PostEffectSettings.vignette (Runtime property descriptor)
- battleground.simulated_scene.PostEffectSettings - **DECLARES_METHOD** -> battleground.simulated_scene.PostEffectSettings._replace (Runtime class dictionary)
- battleground.simulated_scene.PostEffectSettings - **DECLARES_METHOD** -> battleground.simulated_scene.PostEffectSettings._asdict (Runtime class dictionary)
- battleground.simulated_scene.PostEffectSettings - **DECLARES_PROPERTY** -> battleground.simulated_scene.PostEffectSettings.contrast (Runtime property descriptor)
- battleground.simulated_scene.GunInstallationSlot - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_PROPERTY** -> battleground.simulated_scene.GunInstallationSlot.partSlotName (Runtime property descriptor)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_PROPERTY** -> battleground.simulated_scene.GunInstallationSlot.objectSlots (Runtime property descriptor)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_METHOD** -> battleground.simulated_scene.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_METHOD** -> battleground.simulated_scene.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_METHOD** -> battleground.simulated_scene.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_METHOD** -> battleground.simulated_scene.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- battleground.simulated_scene.GunInstallationSlot - **DECLARES_METHOD** -> battleground.simulated_scene.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- battleground.simulated_scene - **IMPORTS** -> logging (Runtime module namespace reference)
- battleground.simulated_scene.SimulationAnimator - **INHERITS** -> helpers.CallbackDelayer.CallbackPauseManager (Runtime class __bases__)
- battleground.simulated_scene.SimulationAnimator - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.finish (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.isInProcess (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.stop (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator._SimulationAnimator__onFinish (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.setTimeScale (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator._SimulationAnimator__startSection (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.tick (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.reset (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.pause (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator._SimulationAnimator__updateTrackAndWheelScroll (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator._SimulationAnimator__stopTick (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator._SimulationAnimator__initSection (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator._SimulationAnimator__setVehiclePosition (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.start (Runtime class dictionary)
- battleground.simulated_scene.SimulationAnimator - **DECLARES_METHOD** -> battleground.simulated_scene.SimulationAnimator.destroy (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **INHERITS** -> CGF.IComponent (Runtime class __bases__)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.activeLayerName (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.syncSubSequences (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.addStopReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.stop (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.layerNames (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.State (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.pause (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.requestLayerChangeByName (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.duration (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.speed (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.requestTime (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.addPauseReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.removePauseReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.transition (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.state (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.start (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.addStartReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.removeStartReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.time (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.requestLayerChange (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.removeStopReaction (Runtime class dictionary)
- battleground.simulated_scene.Sequence - **DECLARES_PROPERTY** -> battleground.simulated_scene.Sequence.activeLayerIdx (Runtime property descriptor)
- battleground.simulated_scene.Sequence - **DECLARES_METHOD** -> battleground.simulated_scene.Sequence.getDurationByLayerName (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene.IMapActivities - **DECLARES_METHOD** -> battleground.simulated_scene.IMapActivities.start (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities - **DECLARES_METHOD** -> battleground.simulated_scene.IMapActivities.setPauseVisuals (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities - **DECLARES_METHOD** -> battleground.simulated_scene.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- battleground.simulated_scene.IMapActivities - **DECLARES_METHOD** -> battleground.simulated_scene.IMapActivities.stop (Runtime class dictionary)
- battleground.simulated_scene.SequenceSnapshotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene - **IMPORTS** -> math_utils (Runtime module namespace reference)
- battleground.simulated_scene.VehicleSequenceParamsAttachedComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battleground.simulated_scene.EffectsController - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__getLoadCallback (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnShellTrajectory (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnHitCone (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController.displayKillCamEffects (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnImpactPoint (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController.hideEdges (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnExplosionSphere (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorImpactPoint (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnSpacedArmorLine (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__removeEdgeDrawer (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__removeGameObjects (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__spawnImpactZone (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController.destroy (Runtime class dictionary)
- battleground.simulated_scene.EffectsController - **DECLARES_METHOD** -> battleground.simulated_scene.EffectsController._EffectsController__setTransformToGameObject (Runtime class dictionary)
- battleground.simulated_scene.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battleground.simulated_scene.SimulatedVehicleType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battleground.simulated_scene - **IMPORTS** -> Event (Runtime module namespace reference)