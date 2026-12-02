# items.readers.prefab_effects_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Visual Effects
- **Identifier:** REPL://module/items.readers.prefab_effects_readers
- **Objects:** 79
- **Updated:** 2026-12-02 11:20:16

## Objects

### items.readers.prefab_effects_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/prefab_effects_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "DecalDesc", 
    "Decals", 
    "Defaults", 
    "EffectDesc", 
    "EffectDescMap", 
    "GunEffectDesc", 
    "GunEffectDescMap", 
    "LOG_ERROR", 
    "ResMgr", 
    "SHELL_TYPES_INDICES", 
    "ShotDefaults", 
    "ShotEffectDesc", 
    "ShotEffectGroups", 
    "ShotEffectItemDesc", 
    "ShotEffects", 
    "_EMPTY_EFFECT", 
    "_EMPTY_SHOT_EFFECT_ITEM", 
    "_readDecal", 
    "_readEffect", 
    "_readGunEffect", 
    "_readShotEffect", 
    "_readShotEffectItem", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "readDecals", 
    "readDefaultPrefabEffects", 
    "readGunEffects", 
    "readShotEffects", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

DecalDesc(idx, priority, prefab)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "idx", 
    "prefab", 
    "priority"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new DecalDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new DecalDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc.idx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc.prefab

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.DecalDesc.priority

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Decals

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Decals(effects, indexes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "effects", 
    "indexes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Decals._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Decals._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Decals object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Decals._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Decals object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Decals.effects

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Decals.indexes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.Defaults

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Defaults(gun, shot)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "gun", 
    "shot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### items.readers.prefab_effects_readers.Defaults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.Defaults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Defaults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.Defaults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Defaults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.Defaults.gun

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

**Additional Topics:** Equipment and Consumables, Turrets and Guns

### items.readers.prefab_effects_readers.Defaults.shot

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EffectDesc(prefab,)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "prefab"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EffectDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EffectDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDesc.prefab

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDescMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.EffectDescMap._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.EffectDescMap"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GunEffectDesc(idx, explosion, groundwave, replaces)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "explosion", 
    "groundwave", 
    "idx", 
    "replaces"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GunEffectDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GunEffectDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc.explosion

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc.groundwave

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc.idx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDesc.replaces

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDescMap

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.GunEffectDescMap._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDescMap"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotDefaults

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShotDefaults(default, shellTypeEffects)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "default", 
    "shellTypeEffects"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### items.readers.prefab_effects_readers.ShotDefaults._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotDefaults._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShotDefaults object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotDefaults._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShotDefaults object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotDefaults.default

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotDefaults.shellTypeEffects

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShotEffectDesc(idx, defaultHit, defaultVehicleHit, defaultSceneHit, groups)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "defaultHit", 
    "defaultSceneHit", 
    "defaultVehicleHit", 
    "groups", 
    "idx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.readers.prefab_effects_readers.ShotEffectDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShotEffectDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShotEffectDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc.defaultHit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc.defaultSceneHit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc.defaultVehicleHit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### items.readers.prefab_effects_readers.ShotEffectDesc.groups

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectDesc.idx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectGroups._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectGroups"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShotEffectItemDesc(prefab, decal, replaces)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "decal", 
    "prefab", 
    "replaces"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShotEffectItemDesc object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShotEffectItemDesc object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc.decal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc.prefab

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffectItemDesc.replaces

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffects

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShotEffects(effects, indexes)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "effects", 
    "indexes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffects._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffects._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShotEffects object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffects._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShotEffects object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffects.effects

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.ShotEffects.indexes

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers._EMPTY_EFFECT

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "prefab", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "items.readers.prefab_effects_readers.EffectDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers._EMPTY_SHOT_EFFECT_ITEM

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "prefab", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "decal", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replaces", 
      "type": "__builtin__.frozenset"
    }
  ], 
  "class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers._readDecal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers._readEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers._readGunEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers._readShotEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, decals, idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers._readShotEffectItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, decals)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.readDecals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### items.readers.prefab_effects_readers.readDefaultPrefabEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.readGunEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### items.readers.prefab_effects_readers.readShotEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath, decals)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- items.readers.prefab_effects_readers.GunEffectDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.GunEffectDesc.explosion (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.GunEffectDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.GunEffectDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.GunEffectDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.GunEffectDesc.replaces (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.GunEffectDesc.idx (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.GunEffectDesc.groundwave (Runtime property descriptor)
- items.readers.prefab_effects_readers - **EXPOSES_RUNTIME_INSTANCE** -> items.readers.prefab_effects_readers.EffectDesc (Instance found in module global namespace)
- items.readers.prefab_effects_readers - **IMPORTS** -> typing (Runtime module namespace reference)
- items.readers.prefab_effects_readers.EffectDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.EffectDesc.prefab (Runtime property descriptor)
- items.readers.prefab_effects_readers.EffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.EffectDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.EffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.EffectDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.EffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.EffectDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectItemDesc.prefab (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectItemDesc.replaces (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectItemDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectItemDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectItemDesc.decal (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectItemDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectItemDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.prefab_effects_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.prefab_effects_readers.Defaults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.Defaults - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.Defaults.shot (Runtime property descriptor)
- items.readers.prefab_effects_readers.Defaults - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.Defaults._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.Defaults - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.Defaults.gun (Runtime property descriptor)
- items.readers.prefab_effects_readers.Defaults - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.Defaults._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.Defaults - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.Defaults._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffects - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffects._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffects.indexes (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffects - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffects._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffects._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffects.effects (Runtime property descriptor)
- items.readers.prefab_effects_readers.EffectDescMap - **INHERITS** -> typing.Dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDescMap - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDescMap - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDescMap - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.EffectDescMap._gorg (Runtime class dictionary)
- items.readers.prefab_effects_readers.DecalDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.DecalDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.DecalDesc.prefab (Runtime property descriptor)
- items.readers.prefab_effects_readers.DecalDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.DecalDesc.idx (Runtime property descriptor)
- items.readers.prefab_effects_readers.DecalDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.DecalDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.DecalDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.DecalDesc.priority (Runtime property descriptor)
- items.readers.prefab_effects_readers.DecalDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.DecalDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.DecalDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.DecalDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectDesc.defaultHit (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectDesc.groups (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectDesc.idx (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectDesc.defaultVehicleHit (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotEffectDesc.defaultSceneHit (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectGroups - **INHERITS** -> typing.Dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectGroups - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectGroups - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectGroups - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotEffectGroups._gorg (Runtime class dictionary)
- items.readers.prefab_effects_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.prefab_effects_readers.Decals - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.Decals - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.Decals._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.Decals - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.Decals.indexes (Runtime property descriptor)
- items.readers.prefab_effects_readers.Decals - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.Decals._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.Decals - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.Decals._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.Decals - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.Decals.effects (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotDefaults - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotDefaults - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotDefaults.default (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotDefaults - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotDefaults._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotDefaults - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotDefaults._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotDefaults - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.ShotDefaults._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotDefaults - **DECLARES_PROPERTY** -> items.readers.prefab_effects_readers.ShotDefaults.shellTypeEffects (Runtime property descriptor)
- items.readers.prefab_effects_readers - **EXPOSES_RUNTIME_INSTANCE** -> items.readers.prefab_effects_readers.ShotEffectItemDesc (Instance found in module global namespace)
- items.readers.prefab_effects_readers.GunEffectDescMap - **INHERITS** -> typing.Dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDescMap - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDescMap - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDescMap - **DECLARES_METHOD** -> items.readers.prefab_effects_readers.GunEffectDescMap._gorg (Runtime class dictionary)