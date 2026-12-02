# skeletons.vehicle_appearance_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.vehicle_appearance_cache
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:49

## Objects

### skeletons.vehicle_appearance_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/vehicle_appearance_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IAppearanceCache"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache.getAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache.loadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache.removeAppearance

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache.stopLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### skeletons.vehicle_appearance_cache.IAppearanceCache.unloadResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Vehicles

## Relationships

- skeletons.vehicle_appearance_cache.IAppearanceCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.vehicle_appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> skeletons.vehicle_appearance_cache.IAppearanceCache.unloadResources (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> skeletons.vehicle_appearance_cache.IAppearanceCache.loadResources (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> skeletons.vehicle_appearance_cache.IAppearanceCache.stopLoading (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> skeletons.vehicle_appearance_cache.IAppearanceCache.clear (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> skeletons.vehicle_appearance_cache.IAppearanceCache.removeAppearance (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache - **DECLARES_METHOD** -> skeletons.vehicle_appearance_cache.IAppearanceCache.getAppearance (Runtime class dictionary)