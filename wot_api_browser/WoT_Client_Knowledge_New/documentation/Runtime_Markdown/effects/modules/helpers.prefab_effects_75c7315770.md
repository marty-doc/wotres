# helpers.prefab_effects

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/helpers.prefab_effects
- **Objects:** 18
- **Updated:** 2026-12-02 11:18:19

## Objects

### helpers.prefab_effects

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/prefab_effects.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "INVALID_EFFECT_INDEX", 
    "IS_DEVELOPMENT", 
    "VEHICLE_HIT_EFFECT", 
    "_DEFAULT_ENABLED_FOR_BATTLE", 
    "_cachedPrefabEffectsAvailable", 
    "_checkHitTypeOverride", 
    "_resolveShotEffectItem", 
    "absolute_import", 
    "getDebugForceHitType", 
    "getPrefabEffectsAvailable", 
    "resetCachePrefabEffectsEnabledForBattle", 
    "resolveDamageStickerPrefab", 
    "resolveGunPrefabEffects", 
    "resolvePrefabStickerID", 
    "resolveShotPrefabEffect", 
    "setCachePrefabEffectsEnabledForBattle", 
    "setPrefabEffectsEnabledForBattle", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.INVALID_EFFECT_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

255

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.VEHICLE_HIT_EFFECT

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

**Additional Topics:** Equipment and Consumables, Vehicles

### helpers.prefab_effects.VEHICLE_HIT_EFFECT.getEffectGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hitEffect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.prefab_effects.VEHICLE_HIT_EFFECT"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### helpers.prefab_effects._DEFAULT_ENABLED_FOR_BATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.prefab_effects._cachedPrefabEffectsAvailable

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects._checkHitTypeOverride

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects._resolveShotEffectItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.getDebugForceHitType

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getDebugForceHitType() -> Optional[int]

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.prefab_effects.getPrefabEffectsAvailable

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getPrefabEffectsAvailable() -> bool

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.resetCachePrefabEffectsEnabledForBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.prefab_effects.resolveDamageStickerPrefab

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### helpers.prefab_effects.resolveGunPrefabEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunPrefabEffects)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.resolvePrefabStickerID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### helpers.prefab_effects.resolveShotPrefabEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefabEffIndex, hitType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.prefab_effects.setCachePrefabEffectsEnabledForBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enabledForBattle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.prefab_effects.setPrefabEffectsEnabledForBattle

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setPrefabEffectsEnabledForBattle(enabledForBattle: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- helpers.prefab_effects - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- helpers.prefab_effects.VEHICLE_HIT_EFFECT - **DECLARES_METHOD** -> helpers.prefab_effects.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)