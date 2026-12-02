# items.readers.chassis_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.readers.chassis_readers
- **Objects:** 23
- **Updated:** 2026-12-02 11:20:15

## Objects

### items.readers.chassis_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/readers/chassis_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "IS_CLIENT", 
    "IS_EDITOR", 
    "IS_UE_EDITOR", 
    "LOG_ERROR", 
    "ResMgr", 
    "SplineTrackPairDesc", 
    "Vehicular", 
    "_xml", 
    "absolute_import", 
    "chassis_components", 
    "component_constants", 
    "intern", 
    "lrange", 
    "math", 
    "readGroundNodesAndGroups", 
    "readLeveredSuspension", 
    "readSplineConfig", 
    "readSplineTrackPairDesc", 
    "readTraces", 
    "readTrackBasicParams", 
    "readTrackNodes", 
    "readTrackSplineParams", 
    "readWheelsAndGroups", 
    "shared_readers"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Vehicle Physics and Movement

### items.readers.chassis_readers.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.IS_UE_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.SplineTrackPairDesc

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getModelSet", 
    "atlasUTiles", 
    "atlasVTiles", 
    "leftDesc", 
    "prerequisites", 
    "rightDesc", 
    "segment2ModelLeft", 
    "segment2ModelRight", 
    "segment2Offset", 
    "segmentLength", 
    "segmentModelLeft", 
    "segmentModelRight", 
    "segmentModelSets", 
    "segmentOffset", 
    "trackPairIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.SplineTrackPairDesc._getModelSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelSetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Modes and Scenarios

### items.readers.chassis_readers.SplineTrackPairDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Modes and Scenarios

### items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelRight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Modes and Scenarios

### items.readers.chassis_readers.SplineTrackPairDesc.segmentModelLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Modes and Scenarios

### items.readers.chassis_readers.SplineTrackPairDesc.segmentModelRight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.readers.chassis_readers.SplineTrackPairDesc"
}

**Additional Topics:** Vehicle Physics and Movement, Battle Modes and Scenarios

### items.readers.chassis_readers.intern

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

### items.readers.chassis_readers.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicle Physics and Movement

### items.readers.chassis_readers.readGroundNodesAndGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, XML and Game Configuration

### items.readers.chassis_readers.readLeveredSuspension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.readSplineConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Vehicle Physics and Movement

### items.readers.chassis_readers.readSplineTrackPairDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.readTraces

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, centerOffset, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.readTrackBasicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.readTrackNodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, XML and Game Configuration

### items.readers.chassis_readers.readTrackSplineParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.readers.chassis_readers.readWheelsAndGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

## Relationships

- items.readers.chassis_readers.SplineTrackPairDesc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.readers.chassis_readers.SplineTrackPairDesc - **DECLARES_METHOD** -> items.readers.chassis_readers.SplineTrackPairDesc._getModelSet (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc - **DECLARES_METHOD** -> items.readers.chassis_readers.SplineTrackPairDesc.segmentModelLeft (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc - **DECLARES_METHOD** -> items.readers.chassis_readers.SplineTrackPairDesc.segmentModelRight (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc - **DECLARES_METHOD** -> items.readers.chassis_readers.SplineTrackPairDesc.prerequisites (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc - **DECLARES_METHOD** -> items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelRight (Runtime class dictionary)
- items.readers.chassis_readers.SplineTrackPairDesc - **DECLARES_METHOD** -> items.readers.chassis_readers.SplineTrackPairDesc.segment2ModelLeft (Runtime class dictionary)
- items.readers.chassis_readers - **IMPORTS** -> Vehicular (Runtime module namespace reference)
- items.readers.chassis_readers - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- items.readers.chassis_readers - **IMPORTS** -> items.components.chassis_components (Runtime module namespace reference)
- items.readers.chassis_readers - **IMPORTS** -> items.readers.shared_readers (Runtime module namespace reference)
- items.readers.chassis_readers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.readers.chassis_readers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.readers.chassis_readers - **IMPORTS** -> math (Runtime module namespace reference)