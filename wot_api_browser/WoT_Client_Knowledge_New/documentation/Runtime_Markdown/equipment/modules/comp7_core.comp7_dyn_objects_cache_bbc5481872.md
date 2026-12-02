# comp7_core.comp7_dyn_objects_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.comp7_dyn_objects_cache
- **Objects:** 34
- **Updated:** 2026-12-02 10:58:30

## Objects

### comp7_core.comp7_dyn_objects_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "CGF", 
    "Comp7DynObjects", 
    "DynObjectsBase", 
    "PoiType", 
    "_CONFIG_PATH", 
    "_PointsOfInterestConfig", 
    "_SpawnPointsConfig", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_AOE_HEAL_KEY", 
    "_Comp7DynObjects__ALL_KEYS", 
    "_Comp7DynObjects__collectPrefabsToCache", 
    "_Comp7DynObjects__isPoiTypePresentOnArena", 
    "_Comp7DynObjects__readPrefab", 
    "_ILLUMINATION_FLARE_KEY", 
    "_SPAWNPOINT_VISUAL_PATH_KEY", 
    "clear", 
    "destroy", 
    "getAoeHealPrefab", 
    "getPointOfInterestConfig", 
    "getSpawnPointsConfig", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__collectPrefabsToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__isPoiTypePresentOnArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (poiType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

**Additional Topics:** Battle Logic

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__readPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dataSection, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

**Additional Topics:** Damage and Destruction

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getAoeHealPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getPointOfInterestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getSpawnPointsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects"
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase"
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Damage and Destruction

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Aiming and Accuracy, Visual Effects

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getHealPointEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Visual Effects

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getInspiringEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase"
}

**Additional Topics:** Visual Effects

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase"
}

### comp7_core.comp7_dyn_objects_cache.PoiType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ARTILLERY", 
    "ILLUMINATION_FLARE", 
    "RECON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_core.comp7_dyn_objects_cache.PoiType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.PoiType"
}

**Additional Topics:** Localization and Text

### comp7_core.comp7_dyn_objects_cache._CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/dynamic_objects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "createFromXML", 
    "getPointOfInterestPrefab", 
    "getPrefabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.createFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPrefabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SpawnPointsConfig__readColors", 
    "_SpawnPointsConfig__readVisualsPath", 
    "createFromXML", 
    "getColor", 
    "getVisualPath", 
    "overTerrainHeight", 
    "size"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.createFromXML

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMyOwn, isConfirmed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getVisualPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, positionNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** File System and Packages, Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.overTerrainHeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Maps and Environment, Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.size

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

**Additional Topics:** Resources and Configuration

### comp7_core.comp7_dyn_objects_cache._logger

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

**Additional Topics:** Logging and Diagnostics

## Relationships

- comp7_core.comp7_dyn_objects_cache - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPrefabs (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.createFromXML (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.DynObjectsBase.clear (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.DynObjectsBase.init (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.DynObjectsBase.destroy (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache - **IMPORTS** -> CGF (Runtime module namespace reference)
- comp7_core.comp7_dyn_objects_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.comp7_dyn_objects_cache - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **INHERITS** -> dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.init (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.clear (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__collectPrefabsToCache (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getAoeHealPrefab (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__isPoiTypePresentOnArena (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getSpawnPointsConfig (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.destroy (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getPointOfInterestConfig (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__readPrefab (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.PoiType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache.PoiType - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache.PoiType._member_type_ (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getVisualPath (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getColor (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.createFromXML (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_METHOD** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_PROPERTY** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.overTerrainHeight (Runtime property descriptor)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig - **DECLARES_PROPERTY** -> comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.size (Runtime property descriptor)
- comp7_core.comp7_dyn_objects_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)