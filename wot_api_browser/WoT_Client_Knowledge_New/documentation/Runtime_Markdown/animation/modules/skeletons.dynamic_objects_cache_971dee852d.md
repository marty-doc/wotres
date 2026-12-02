# skeletons.dynamic_objects_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.dynamic_objects_cache
- **Objects:** 6
- **Updated:** 2026-12-02 11:22:45

## Objects

### skeletons.dynamic_objects_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/dynamic_objects_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IBattleDynamicObjectsCache"
  ]
}

**Additional Topics:** Equipment and Consumables

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache - **DECLARES_METHOD** -> skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)