# DestructibleStickers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/DestructibleStickers
- **Objects:** 27
- **Updated:** 2026-12-02 10:56:49

## Objects

### DestructibleStickers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DestructibleStickers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DamageFromShotDecoder", 
    "DestructibleStickers", 
    "GpuDecals", 
    "INVALID_EFFECT_INDEX", 
    "VEHICLE_HIT_EFFECT", 
    "VehicleStickers", 
    "_logger", 
    "absolute_import", 
    "game_events", 
    "logging", 
    "math_utils", 
    "resolveDamageStickerPrefab", 
    "resolvePrefabStickerID", 
    "typing"
  ]
}

**Additional Topics:** Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder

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

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.ShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

ShotPoint(componentName, componentIdx, matrix, hitEffectCode, hitEffectGroup, isDynCollision, hitType, shellType, caliber, normal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Ballistics and Shells, Damage and Destruction, Visual Effects, Entities and Components

### DestructibleStickers.DamageFromShotDecoder.collideHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.convertComponentIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, collisionRes, compIdx, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.encodeHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.getPartIndexByNetworkID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, spaceID, networkID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Networking and Protocols, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.getPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (partIndex, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.hasDamaged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleHitEffectCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.parseHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoint, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DamageFromShotDecoder.parseHitPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitPoints, collisionComponent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DamageFromShotDecoder"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DestructibleStickers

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

**Additional Topics:** Timers and Scheduling

### DestructibleStickers.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, prefabEffIndex, hitType, data, collisionComponent, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, damageSticker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DestructibleStickers.addDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DestructibleStickers.delDamageSticker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.DestructibleStickers.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.DestructibleStickers"
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.INVALID_EFFECT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Visual Effects, Timers and Scheduling

### DestructibleStickers.VEHICLE_HIT_EFFECT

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

**Additional Topics:** Visual Effects, Timers and Scheduling, Vehicles

### DestructibleStickers.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructibleStickers.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Visual Effects, Timers and Scheduling, Vehicles

### DestructibleStickers._logger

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

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling

### DestructibleStickers.resolveDamageStickerPrefab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Timers and Scheduling

### DestructibleStickers.resolvePrefabStickerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

## Relationships

- DestructibleStickers - **IMPORTS** -> GpuDecals (Runtime module namespace reference)
- DestructibleStickers - **IMPORTS** -> logging (Runtime module namespace reference)
- DestructibleStickers - **IMPORTS** -> VehicleStickers (Runtime module namespace reference)
- DestructibleStickers - **IMPORTS** -> cgf_modules.game_events (Runtime module namespace reference)
- DestructibleStickers - **IMPORTS** -> math_utils (Runtime module namespace reference)
- DestructibleStickers - **IMPORTS** -> CGF (Runtime module namespace reference)
- DestructibleStickers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- DestructibleStickers.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> DestructibleStickers.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleStickers.DestructibleStickers - **DECLARES_METHOD** -> DestructibleStickers.DestructibleStickers._DestructibleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers - **DECLARES_METHOD** -> DestructibleStickers.DestructibleStickers._DestructibleStickers__delLegacyDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers - **DECLARES_METHOD** -> DestructibleStickers.DestructibleStickers.delDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers - **DECLARES_METHOD** -> DestructibleStickers.DestructibleStickers.destroy (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers - **DECLARES_METHOD** -> DestructibleStickers.DestructibleStickers._DestructibleStickers__addLegacyDamageSticker (Runtime class dictionary)
- DestructibleStickers.DestructibleStickers - **DECLARES_METHOD** -> DestructibleStickers.DestructibleStickers.addDamageSticker (Runtime class dictionary)
- DestructibleStickers - **IMPORTS** -> typing (Runtime module namespace reference)
- DestructibleStickers.DamageFromShotDecoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.ShotPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- DestructibleStickers.DamageFromShotDecoder - **DECLARES_METHOD** -> DestructibleStickers.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- DestructibleStickers - **IMPORTS** -> BigWorld (Runtime module namespace reference)