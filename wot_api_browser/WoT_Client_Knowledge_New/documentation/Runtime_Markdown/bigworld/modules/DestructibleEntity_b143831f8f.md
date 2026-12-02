# DestructibleEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/DestructibleEntity
- **Objects:** 79
- **Updated:** 2026-12-02 10:56:49

## Objects

### DestructibleEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DestructibleEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "DamageFromShotDecoder", 
    "DestructibleEntity", 
    "DestructibleEntityState", 
    "DestructibleStickers", 
    "Math", 
    "SegmentCollisionResultExt", 
    "VEHICLE_HIT_EFFECT", 
    "_FET", 
    "_logger", 
    "absolute_import", 
    "destructible_entities", 
    "logging", 
    "nextTick", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder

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

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Entities and Components, Ballistics and Shells, Damage and Destruction, Visual Effects

### DestructibleEntity.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Entities and Components, Damage and Destruction, Equipment and Consumables, User Interface

### DestructibleEntity.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Networking and Protocols

### DestructibleEntity.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Networking and Protocols

### DestructibleEntity.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity._DestructibleEntity__checkStateTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Timers and Scheduling, Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity._DestructibleEntity__setPickingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity._DestructibleEntity__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.DestructibleEntity.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.getGuiNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, XML and Game Configuration

### DestructibleEntity.DestructibleEntity.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.getStateBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName, partIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.isDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.isDestructibleComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntity.DestructibleEntity.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, attackerID, attackReasonID, hitFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleEntity.set_health

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.set_isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, damage, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntity.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitEffectCode, damage, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntity"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DestructibleEntityStateComponent", 
    "_DestructibleEntityState__playEffect", 
    "_DestructibleEntityState__stopEffect", 
    "activate", 
    "collideAllWorld", 
    "damageStickers", 
    "deactivate", 
    "destroy", 
    "guiNode", 
    "isDestructibleComponent", 
    "isTriggered", 
    "name", 
    "onActivate", 
    "onResourcesLoaded", 
    "prereqs", 
    "reduceSegmentLength", 
    "setParent"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.DestructibleEntityStateComponent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntity.DestructibleEntityState._DestructibleEntityState__playEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectName, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState._DestructibleEntityState__stopEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.collideAllWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.damageStickers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleEntityState.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.guiNode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, XML and Game Configuration

### DestructibleEntity.DestructibleEntityState.isDestructibleComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntity.DestructibleEntityState.isTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.onActivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.prereqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaceId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.reduceSegmentLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitCompIndx, segStart, segEnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleEntityState.setParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleEntityState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity.DestructibleStickers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_DestructibleStickers__LOD_DISTANCE", 
    "_DestructibleStickers__addLegacyDamageSticker", 
    "_DestructibleStickers__addParametrizedDamageSticker", 
    "_DestructibleStickers__delLegacyDamageSticker", 
    "addDamageSticker", 
    "delDamageSticker", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damageSticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.DestructibleStickers.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.SegmentCollisionResultExt

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SegmentCollisionResultExt(dist, hitAngleCos, matInfo, compName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compName", 
    "dist", 
    "hitAngleCos", 
    "matInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SegmentCollisionResultExt object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SegmentCollisionResultExt object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt.compName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt.dist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt.hitAngleCos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.SegmentCollisionResultExt.matInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructibleEntity.SegmentCollisionResultExt"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text

### DestructibleEntity.VEHICLE_HIT_EFFECT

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

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Vehicles

### DestructibleEntity.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleEntity.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Vehicles

### DestructibleEntity._FET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### DestructibleEntity._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DestructibleEntity.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Timers and Scheduling

### DestructibleEntity.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### DestructibleEntity.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- DestructibleEntity - **IMPORTS** -> logging (Runtime module namespace reference)
- DestructibleEntity._FET - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntity.DestructibleEntityState - **INHERITS** -> cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.activate (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.onResourcesLoaded (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.prereqs (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.onActivate (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.isTriggered (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_PROPERTY** -> DestructibleEntity.DestructibleEntityState.damageStickers (Runtime property descriptor)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.DestructibleEntityStateComponent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.isDestructibleComponent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState._DestructibleEntityState__stopEffect (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_PROPERTY** -> DestructibleEntity.DestructibleEntityState.name (Runtime property descriptor)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.collideAllWorld (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.deactivate (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.setParent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.reduceSegmentLength (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState._DestructibleEntityState__playEffect (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntityState.destroy (Runtime class dictionary)
- DestructibleEntity.DestructibleEntityState - **DECLARES_PROPERTY** -> DestructibleEntity.DestructibleEntityState.guiNode (Runtime property descriptor)
- DestructibleEntity - **IMPORTS** -> destructible_entities (Runtime module namespace reference)
- DestructibleEntity - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- DestructibleEntity.DestructibleEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.onHealthChanged (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.showDamageFromExplosion (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.set_health (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickersDelayed (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.set_isActive (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.showDamageFromShot (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.isDestructibleComponent (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.getMatinfo (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.isAlive (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.getGuiNode (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.drawEdge (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.getStateBounds (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity._DestructibleEntity__setDamageStickers (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.prerequisites (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.onEnterWorld (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity._DestructibleEntity__setPickingEnabled (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity._DestructibleEntity__checkStateTriggers (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.set_damageStickers (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.collideSegmentExt (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_PROPERTY** -> DestructibleEntity.DestructibleEntity.isPlayerTeam (Runtime property descriptor)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.onLeaveWorld (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.removeEdge (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity._DestructibleEntity__updateState (Runtime class dictionary)
- DestructibleEntity.DestructibleEntity - **DECLARES_METHOD** -> DestructibleEntity.DestructibleEntity.isDestroyed (Runtime class dictionary)
- DestructibleEntity.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> DestructibleEntity.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- DestructibleEntity - **IMPORTS** -> Math (Runtime module namespace reference)
- DestructibleEntity.DestructibleStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntity.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntity.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntity.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntity.DestructibleStickers.delDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntity.DestructibleStickers.destroy (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntity.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker (Runtime class dictionary)
- DestructibleEntity.DestructibleStickers - **DECLARES_METHOD** -> DestructibleEntity.DestructibleStickers.addDamageSticker (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> DestructibleEntity.SegmentCollisionResultExt.dist (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_METHOD** -> DestructibleEntity.SegmentCollisionResultExt._make (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_METHOD** -> DestructibleEntity.SegmentCollisionResultExt._replace (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_METHOD** -> DestructibleEntity.SegmentCollisionResultExt._asdict (Runtime class dictionary)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> DestructibleEntity.SegmentCollisionResultExt.compName (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> DestructibleEntity.SegmentCollisionResultExt.hitAngleCos (Runtime property descriptor)
- DestructibleEntity.SegmentCollisionResultExt - **DECLARES_PROPERTY** -> DestructibleEntity.SegmentCollisionResultExt.matInfo (Runtime property descriptor)
- DestructibleEntity.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- DestructibleEntity.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleEntity.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- DestructibleEntity - **IMPORTS** -> BigWorld (Runtime module namespace reference)