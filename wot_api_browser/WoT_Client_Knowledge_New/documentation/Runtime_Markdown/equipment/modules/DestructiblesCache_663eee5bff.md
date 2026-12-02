# DestructiblesCache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/DestructiblesCache
- **Objects:** 78
- **Updated:** 2026-12-02 10:56:49

## Objects

### DestructiblesCache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/DestructiblesCache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "CUSTOM_DESTRUCTIBLE_TAGS", 
    "DESTRUCTIBLES_CONFIG_FILE", 
    "DESTRUCTIBLES_EFFECTS_FILE", 
    "DESTRUCTIBLE_MATKIND", 
    "DESTR_STATE_NAME_DESTROYED", 
    "DESTR_STATE_NAME_FALLEN", 
    "DESTR_STATE_NAME_UNDAMAGED", 
    "DESTR_TYPE_FALLING_ATOM", 
    "DESTR_TYPE_FRAGILE", 
    "DESTR_TYPE_STRUCTURE", 
    "DESTR_TYPE_TREE", 
    "DestructiblesCache", 
    "EFFECT_MATERIALS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "EffectsList", 
    "FALLING_DESTRUCTIBLES_IGNORE_ANGLE", 
    "FALLING_DESTRUCTIBLES_IGNORE_SIN", 
    "GLOBAL_CHUNK_ID", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "PI", 
    "RADIUS_FOR_LOCATION_AD", 
    "ResMgr", 
    "SEARCH_AD_RADIUS", 
    "SPT_MATKIND_SOLID", 
    "STATIC_OBSTACLE_ID", 
    "SoftException", 
    "TREE_TAG", 
    "_INV_CHUNK_RANGE", 
    "_parseFragileMaterialName", 
    "_parseMaterialName", 
    "_readAndMapEffect", 
    "_readDestructiblePhysicParams", 
    "_readDestructiblesEffects", 
    "_readEffectsTimeLine", 
    "_readFloatArray", 
    "_readIntArray", 
    "_readPreferredTiltDirections", 
    "_readProjectilePiercingPowerReduction", 
    "_readStringArray", 
    "absolute_import", 
    "areaDestructiblesPositionFromChunkID", 
    "chunkIDFromChunkIndexes", 
    "chunkIDFromChunkPosition", 
    "chunkIDFromPosition", 
    "chunkIndexesFromChunkID", 
    "chunkIndexesFromPosition", 
    "controllerPositionFromChunkID", 
    "decodeDestructibleModule", 
    "decodeFallenColumn", 
    "decodeFallenTree", 
    "decodeFragile", 
    "decodeUint16", 
    "encodeDestructibleModule", 
    "encodeFallenColumn", 
    "encodeFallenTree", 
    "encodeFragile", 
    "encodeUint16", 
    "intern", 
    "items", 
    "lfilter", 
    "lmap", 
    "math", 
    "packAngleToUint", 
    "print_function", 
    "round_py2_style_int", 
    "scaledDestructibleHealth", 
    "unpackAngleFromUint", 
    "viewitems"
  ]
}

### DestructiblesCache.DESTRUCTIBLES_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/destructibles.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### DestructiblesCache.DESTRUCTIBLES_EFFECTS_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/destructibles_effects.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Visual Effects

### DestructiblesCache.DESTRUCTIBLE_MATKIND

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

### DestructiblesCache.DESTR_STATE_NAME_DESTROYED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

destroyed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction

### DestructiblesCache.DESTR_STATE_NAME_FALLEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fallen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### DestructiblesCache.DESTR_STATE_NAME_UNDAMAGED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undamaged

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction

### DestructiblesCache.DESTR_TYPE_FALLING_ATOM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DESTR_TYPE_FRAGILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DESTR_TYPE_STRUCTURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DESTR_TYPE_TREE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DestructiblesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_DestructiblesCache__readAchievementTag", 
    "_DestructiblesCache__readExplosive", 
    "_DestructiblesCache__readFallingAtom", 
    "_DestructiblesCache__readFragile", 
    "_DestructiblesCache__readStructure", 
    "_DestructiblesCache__readTree", 
    "getDescByFilename", 
    "getDescByID", 
    "getDescIDByFilename", 
    "getEffect", 
    "maxHpForShootingThrough", 
    "projectilePiercingPowerReduction", 
    "unitVehicleMass"
  ], 
  "bases": []
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readAchievementTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section, desc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

**Additional Topics:** Progression and Economy

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readExplosive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragileSec, desc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readFallingAtom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fallingSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readFragile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragileSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readStructure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, structSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readTree

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, treeSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getDescByFilename

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getDescByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getDescIDByFilename

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

**Additional Topics:** Visual Effects

### DestructiblesCache.DestructiblesCache.maxHpForShootingThrough

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.projectilePiercingPowerReduction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

**Additional Topics:** Ballistics and Shells, Penetration and Ricochets

### DestructiblesCache.DestructiblesCache.unitVehicleMass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

**Additional Topics:** Vehicles

### DestructiblesCache.FALLING_DESTRUCTIBLES_IGNORE_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.785398163397

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.FALLING_DESTRUCTIBLES_IGNORE_SIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.707106781187

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.GLOBAL_CHUNK_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

65278

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### DestructiblesCache.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### DestructiblesCache.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### DestructiblesCache.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### DestructiblesCache.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### DestructiblesCache.PI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.14159265359

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.RADIUS_FOR_LOCATION_AD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.SEARCH_AD_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.SPT_MATKIND_SOLID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

71

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.STATIC_OBSTACLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.SoftException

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

**Additional Topics:** Logging and Diagnostics

### DestructiblesCache.TREE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tree

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### DestructiblesCache._INV_CHUNK_RANGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### DestructiblesCache._parseFragileMaterialName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matName, filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### DestructiblesCache._parseMaterialName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matName, filename)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

### DestructiblesCache._readAndMapEffect

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### DestructiblesCache._readDestructiblePhysicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache._readDestructiblesEffects

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### DestructiblesCache._readEffectsTimeLine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects

### DestructiblesCache._readFloatArray

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache._readIntArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sec, count)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache._readPreferredTiltDirections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache._readProjectilePiercingPowerReduction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Penetration and Ricochets

### DestructiblesCache._readStringArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sec, count)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.areaDestructiblesPositionFromChunkID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chunkID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.chunkIDFromChunkIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gridX, gridZ)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.chunkIDFromChunkPosition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.chunkIDFromPosition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.chunkIndexesFromChunkID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.chunkIndexesFromPosition

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.controllerPositionFromChunkID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chunkID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### DestructiblesCache.decodeDestructibleModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.decodeFallenColumn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.decodeFallenTree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.decodeFragile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.decodeUint16

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.encodeDestructibleModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destrID, matKind, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.encodeFallenColumn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destrID, fallYaw, fallSpeed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.encodeFallenTree

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destrID, fallYaw, fallPitchConstr, fallSpeed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.encodeFragile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (destrID, isShotDamage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.encodeUint16

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### DestructiblesCache.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Maps and Environment

### DestructiblesCache.packAngleToUint

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

packAngleToUint(arg0: float, arg1: int) -> int

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### DestructiblesCache.scaledDestructibleHealth

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scale, refHealth)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### DestructiblesCache.unpackAngleFromUint

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

unpackAngleFromUint(arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DestructiblesCache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- DestructiblesCache - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- DestructiblesCache - **IMPORTS** -> Math (Runtime module namespace reference)
- DestructiblesCache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache._DestructiblesCache__readFragile (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache._DestructiblesCache__readTree (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache.getDescIDByFilename (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_PROPERTY** -> DestructiblesCache.DestructiblesCache.maxHpForShootingThrough (Runtime property descriptor)
- DestructiblesCache.DestructiblesCache - **DECLARES_PROPERTY** -> DestructiblesCache.DestructiblesCache.unitVehicleMass (Runtime property descriptor)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache.getDescByFilename (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache._DestructiblesCache__readExplosive (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache._DestructiblesCache__readAchievementTag (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache.getDescByID (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache._DestructiblesCache__readStructure (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_PROPERTY** -> DestructiblesCache.DestructiblesCache.projectilePiercingPowerReduction (Runtime property descriptor)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache.getEffect (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache - **DECLARES_METHOD** -> DestructiblesCache.DestructiblesCache._DestructiblesCache__readFallingAtom (Runtime class dictionary)
- DestructiblesCache - **IMPORTS** -> helpers.EffectsList (Runtime module namespace reference)
- DestructiblesCache - **IMPORTS** -> math (Runtime module namespace reference)
- DestructiblesCache - **IMPORTS** -> items (Runtime module namespace reference)