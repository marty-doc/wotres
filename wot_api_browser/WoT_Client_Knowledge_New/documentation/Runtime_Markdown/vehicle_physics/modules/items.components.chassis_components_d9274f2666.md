# items.components.chassis_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Physics and Movement
- **Identifier:** REPL://module/items.components.chassis_components
- **Objects:** 169
- **Updated:** 2026-12-02 11:20:07

## Objects

### items.components.chassis_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/components/chassis_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "GroundNode", 
    "GroundNodeGroup", 
    "LeveredSuspensionConfig", 
    "ReflectionMetaclass", 
    "SplineConfig", 
    "SplineSegmentModelSet", 
    "SplineTrackPairDesc", 
    "SuspensionLever", 
    "Traces", 
    "TrackBasicVisualParams", 
    "TrackDebrisParams", 
    "TrackNode", 
    "TrackPair", 
    "TrackPairDebris", 
    "TrackPairParams", 
    "TrackSplineParams", 
    "Wheel", 
    "WheelGroup", 
    "WheelsConfig", 
    "absolute_import", 
    "namedtuple", 
    "path_builder", 
    "reflectedNamedTuple", 
    "viewitems", 
    "with_metaclass"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.GroundNode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GroundNode(nodeName, affectedWheelName, isLeft, minOffset, maxOffset, collisionSamplesCount, hasLiftMode)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affectedWheelName", 
    "collisionSamplesCount", 
    "hasLiftMode", 
    "isLeft", 
    "maxOffset", 
    "minOffset", 
    "nodeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.GroundNode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroundNode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroundNode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode.affectedWheelName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode.collisionSamplesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode.hasLiftMode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.GroundNode.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode.maxOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode.minOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNode.nodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

GroundNodeGroup(isLeft, minOffset, maxOffset, nodesTemplate, affectedWheelsTemplate, nodesCount, startIndex, collisionSamplesCount, hasLiftMode)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affectedWheelsTemplate", 
    "collisionSamplesCount", 
    "hasLiftMode", 
    "isLeft", 
    "maxOffset", 
    "minOffset", 
    "nodesCount", 
    "nodesTemplate", 
    "startIndex"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.GroundNodeGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new GroundNodeGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new GroundNodeGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.affectedWheelsTemplate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.collisionSamplesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.hasLiftMode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.GroundNodeGroup.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.maxOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.minOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.nodesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.nodesTemplate

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.GroundNodeGroup.startIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.GroundNodeGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.LeveredSuspensionConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

LeveredSuspensionConfig(levers, interpolationSpeedMul, lodSettings, activePostmortem)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activePostmortem", 
    "interpolationSpeedMul", 
    "levers", 
    "lodSettings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration

### items.components.chassis_components.LeveredSuspensionConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.LeveredSuspensionConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new LeveredSuspensionConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.LeveredSuspensionConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new LeveredSuspensionConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.LeveredSuspensionConfig.activePostmortem

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.LeveredSuspensionConfig.interpolationSpeedMul

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

### items.components.chassis_components.LeveredSuspensionConfig.levers

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.LeveredSuspensionConfig.lodSettings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.LeveredSuspensionConfig"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.ReflectionMetaclass

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

type(object) -> the object's type
type(name, bases, dict) -> a new type

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### items.components.chassis_components.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.ReflectionMetaclass"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

### items.components.chassis_components.SplineConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SplineConfig(trackPairs, lodDist)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodDist", 
    "trackPairs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.SplineConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.SplineConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SplineConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.SplineConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SplineConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.SplineConfig.lodDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.SplineConfig.trackPairs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.SplineSegmentModelSet

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SplineSegmentModelSet(left, right, secondLeft, secondRight)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "left", 
    "right", 
    "secondLeft", 
    "secondRight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SplineSegmentModelSet object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SplineSegmentModelSet object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet.right

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet.secondLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineSegmentModelSet.secondRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SplineSegmentModelSet"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc._getModelSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelSetName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelSet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc.segment2ModelLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc.segment2ModelRight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc.segmentModelLeft

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SplineTrackPairDesc.segmentModelRight

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SplineTrackPairDesc"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SuspensionLever(startNodeName, jointNodeName, trackNodeName, minAngle, maxAngle, collisionSamplesCount, hasLiftMode, affectedWheelName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "affectedWheelName", 
    "collisionSamplesCount", 
    "hasLiftMode", 
    "jointNodeName", 
    "maxAngle", 
    "minAngle", 
    "startNodeName", 
    "trackNodeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.components.chassis_components.SuspensionLever._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SuspensionLever object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SuspensionLever object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever.affectedWheelName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever.collisionSamplesCount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever.hasLiftMode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever.jointNodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.SuspensionLever.maxAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever.minAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.SuspensionLever.startNodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.SuspensionLever.trackNodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.SuspensionLever"
}

### items.components.chassis_components.Traces

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Traces(lodDist, bufferPrefs, textureSet, centerOffset, size, activePostmortem)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "activePostmortem", 
    "bufferPrefs", 
    "centerOffset", 
    "lodDist", 
    "size", 
    "textureSet"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text, Graphics and Rendering

### items.components.chassis_components.Traces._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Traces object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Traces object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces.activePostmortem

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces.bufferPrefs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces.centerOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces.lodDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces.size

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Traces.textureSet

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Traces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text, Graphics and Rendering

### items.components.chassis_components.TrackBasicVisualParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackBasicVisualParams(lodDist, trackPairs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lodDist", 
    "trackPairs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackBasicVisualParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackBasicVisualParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackBasicVisualParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackBasicVisualParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackBasicVisualParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackBasicVisualParams.lodDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackBasicVisualParams.trackPairs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackBasicVisualParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackDebrisParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackDebrisParams(destructionEffect, physicalParams, destructionEffectData, nodesRemap)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "destructionEffect", 
    "destructionEffectData", 
    "nodesRemap", 
    "physicalParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### items.components.chassis_components.TrackDebrisParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackDebrisParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackDebrisParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackDebrisParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackDebrisParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackDebrisParams.destructionEffect

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### items.components.chassis_components.TrackDebrisParams.destructionEffectData

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Damage and Destruction, Visual Effects, Entities and Components, Equipment and Consumables

### items.components.chassis_components.TrackDebrisParams.nodesRemap

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackDebrisParams.physicalParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackDebrisParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackNode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackNode(name, isLeft, initialOffset, leftNodeName, rightNodeName, damping, elasticity, forwardElasticityCoeff, backwardElasticityCoeff)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "backwardElasticityCoeff", 
    "damping", 
    "elasticity", 
    "forwardElasticityCoeff", 
    "initialOffset", 
    "isLeft", 
    "leftNodeName", 
    "name", 
    "rightNodeName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackNode object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackNode object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.backwardElasticityCoeff

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.damping

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.elasticity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.forwardElasticityCoeff

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.initialOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.leftNodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackNode.rightNodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackNode"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.TrackPair

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackPair(hitTesterManager, materials, healthParams, breakMode)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "breakMode", 
    "healthParams", 
    "hitTester", 
    "hitTesterManager", 
    "materials"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, Entities and Components, Equipment and Consumables

### items.components.chassis_components.TrackPair._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackPair object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackPair object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair.breakMode

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair.healthParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair.hitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair.hitTesterManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPair.materials

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPair"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.chassis_components.TrackPairDebris

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackPairDebris(left, right)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "left", 
    "right"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairDebris._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairDebris._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackPairDebris object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairDebris._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackPairDebris object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairDebris.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairDebris.right

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairDebris"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackPairParams(leftMaterial, rightMaterial, textureScale, tracksDebris)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "leftMaterial", 
    "rightMaterial", 
    "textureScale", 
    "tracksDebris"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Graphics and Rendering, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackPairParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackPairParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackPairParams.leftMaterial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.chassis_components.TrackPairParams.rightMaterial

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.chassis_components.TrackPairParams.textureScale

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Localization and Text

### items.components.chassis_components.TrackPairParams.tracksDebris

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackPairParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TrackSplineParams(thickness, maxAmplitude, maxOffset, gravity)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gravity", 
    "maxAmplitude", 
    "maxOffset", 
    "thickness"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TrackSplineParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TrackSplineParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams.gravity

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams.maxAmplitude

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams.maxOffset

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.TrackSplineParams.thickness

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.TrackSplineParams"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Wheel(index, isLeft, radius, nodeName, isLeading, leadingSyncAngle, hitTesterManager, materials, position)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hitTester", 
    "hitTesterManager", 
    "index", 
    "isLeading", 
    "isLeft", 
    "leadingSyncAngle", 
    "materials", 
    "nodeName", 
    "position", 
    "radius"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.chassis_components.Wheel._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Wheel object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Wheel object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.hitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.hitTesterManager

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.index

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.isLeading

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.leadingSyncAngle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.materials

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### items.components.chassis_components.Wheel.nodeName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, XML and Game Configuration

### items.components.chassis_components.Wheel.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.Wheel.radius

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.Wheel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WheelGroup(isLeft, template, count, startIndex, radius)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "isLeft", 
    "radius", 
    "startIndex", 
    "template"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WheelGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WheelGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup.isLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup.radius

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup.startIndex

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelGroup.template

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelGroup"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.WheelsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WheelsConfig(groups, wheels)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "groups", 
    "wheels"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.WheelsConfig._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.WheelsConfig._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WheelsConfig object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.WheelsConfig._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WheelsConfig object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.WheelsConfig.groups

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.WheelsConfig.wheels

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.components.chassis_components.WheelsConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### items.components.chassis_components.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.reflectedNamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### items.components.chassis_components.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables

### items.components.chassis_components.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Python API and Object Model

## Relationships

- items.components.chassis_components.GroundNode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.minOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNode - **DECLARES_METHOD** -> items.components.chassis_components.GroundNode._make (Runtime class dictionary)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.collisionSamplesCount (Runtime property descriptor)
- items.components.chassis_components.GroundNode - **DECLARES_METHOD** -> items.components.chassis_components.GroundNode._replace (Runtime class dictionary)
- items.components.chassis_components.GroundNode - **DECLARES_METHOD** -> items.components.chassis_components.GroundNode._asdict (Runtime class dictionary)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.maxOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.affectedWheelName (Runtime property descriptor)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.nodeName (Runtime property descriptor)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.isLeft (Runtime property descriptor)
- items.components.chassis_components.GroundNode - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNode.hasLiftMode (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackNode - **DECLARES_METHOD** -> items.components.chassis_components.TrackNode._make (Runtime class dictionary)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.leftNodeName (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.elasticity (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_METHOD** -> items.components.chassis_components.TrackNode._replace (Runtime class dictionary)
- items.components.chassis_components.TrackNode - **DECLARES_METHOD** -> items.components.chassis_components.TrackNode._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.forwardElasticityCoeff (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.backwardElasticityCoeff (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.name (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.initialOffset (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.isLeft (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.damping (Runtime property descriptor)
- items.components.chassis_components.TrackNode - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackNode.rightNodeName (Runtime property descriptor)
- items.components.chassis_components.SplineTrackPairDesc - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.chassis_components.SplineTrackPairDesc - **DECLARES_METHOD** -> items.components.chassis_components.SplineTrackPairDesc._getModelSet (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc - **DECLARES_METHOD** -> items.components.chassis_components.SplineTrackPairDesc.segmentModelLeft (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc - **DECLARES_METHOD** -> items.components.chassis_components.SplineTrackPairDesc.segmentModelRight (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc - **DECLARES_METHOD** -> items.components.chassis_components.SplineTrackPairDesc.prerequisites (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc - **DECLARES_METHOD** -> items.components.chassis_components.SplineTrackPairDesc.segment2ModelRight (Runtime class dictionary)
- items.components.chassis_components.SplineTrackPairDesc - **DECLARES_METHOD** -> items.components.chassis_components.SplineTrackPairDesc.segment2ModelLeft (Runtime class dictionary)
- items.components.chassis_components.Wheel - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.hitTester (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_METHOD** -> items.components.chassis_components.Wheel._make (Runtime class dictionary)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.radius (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_METHOD** -> items.components.chassis_components.Wheel._asdict (Runtime class dictionary)
- items.components.chassis_components.Wheel - **DECLARES_METHOD** -> items.components.chassis_components.Wheel._replace (Runtime class dictionary)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.leadingSyncAngle (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.index (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.nodeName (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.isLeft (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.materials (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.hitTesterManager (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.position (Runtime property descriptor)
- items.components.chassis_components.Wheel - **DECLARES_PROPERTY** -> items.components.chassis_components.Wheel.isLeading (Runtime property descriptor)
- items.components.chassis_components.TrackPairDebris - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackPairDebris - **DECLARES_METHOD** -> items.components.chassis_components.TrackPairDebris._make (Runtime class dictionary)
- items.components.chassis_components.TrackPairDebris - **DECLARES_METHOD** -> items.components.chassis_components.TrackPairDebris._replace (Runtime class dictionary)
- items.components.chassis_components.TrackPairDebris - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPairDebris.right (Runtime property descriptor)
- items.components.chassis_components.TrackPairDebris - **DECLARES_METHOD** -> items.components.chassis_components.TrackPairDebris._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackPairDebris - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPairDebris.left (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackPairParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackPairParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackPairParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackPairParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackPairParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackPairParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackPairParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPairParams.textureScale (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPairParams.tracksDebris (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPairParams.leftMaterial (Runtime property descriptor)
- items.components.chassis_components.TrackPairParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPairParams.rightMaterial (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.affectedWheelsTemplate (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.minOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_METHOD** -> items.components.chassis_components.GroundNodeGroup._make (Runtime class dictionary)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.collisionSamplesCount (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_METHOD** -> items.components.chassis_components.GroundNodeGroup._replace (Runtime class dictionary)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.startIndex (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_METHOD** -> items.components.chassis_components.GroundNodeGroup._asdict (Runtime class dictionary)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.maxOffset (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.nodesTemplate (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.isLeft (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.nodesCount (Runtime property descriptor)
- items.components.chassis_components.GroundNodeGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.GroundNodeGroup.hasLiftMode (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_PROPERTY** -> items.components.chassis_components.SplineSegmentModelSet.right (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_METHOD** -> items.components.chassis_components.SplineSegmentModelSet._make (Runtime class dictionary)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_METHOD** -> items.components.chassis_components.SplineSegmentModelSet._replace (Runtime class dictionary)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_METHOD** -> items.components.chassis_components.SplineSegmentModelSet._asdict (Runtime class dictionary)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_PROPERTY** -> items.components.chassis_components.SplineSegmentModelSet.secondLeft (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_PROPERTY** -> items.components.chassis_components.SplineSegmentModelSet.secondRight (Runtime property descriptor)
- items.components.chassis_components.SplineSegmentModelSet - **DECLARES_PROPERTY** -> items.components.chassis_components.SplineSegmentModelSet.left (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackDebrisParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackDebrisParams.physicalParams (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackDebrisParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackDebrisParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackDebrisParams.destructionEffect (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackDebrisParams.nodesRemap (Runtime property descriptor)
- items.components.chassis_components.TrackDebrisParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackDebrisParams.destructionEffectData (Runtime property descriptor)
- items.components.chassis_components.Traces - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.Traces - **DECLARES_METHOD** -> items.components.chassis_components.Traces._make (Runtime class dictionary)
- items.components.chassis_components.Traces - **DECLARES_PROPERTY** -> items.components.chassis_components.Traces.centerOffset (Runtime property descriptor)
- items.components.chassis_components.Traces - **DECLARES_METHOD** -> items.components.chassis_components.Traces._replace (Runtime class dictionary)
- items.components.chassis_components.Traces - **DECLARES_PROPERTY** -> items.components.chassis_components.Traces.lodDist (Runtime property descriptor)
- items.components.chassis_components.Traces - **DECLARES_METHOD** -> items.components.chassis_components.Traces._asdict (Runtime class dictionary)
- items.components.chassis_components.Traces - **DECLARES_PROPERTY** -> items.components.chassis_components.Traces.activePostmortem (Runtime property descriptor)
- items.components.chassis_components.Traces - **DECLARES_PROPERTY** -> items.components.chassis_components.Traces.size (Runtime property descriptor)
- items.components.chassis_components.Traces - **DECLARES_PROPERTY** -> items.components.chassis_components.Traces.bufferPrefs (Runtime property descriptor)
- items.components.chassis_components.Traces - **DECLARES_PROPERTY** -> items.components.chassis_components.Traces.textureSet (Runtime property descriptor)
- items.components.chassis_components.SplineConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.SplineConfig - **DECLARES_METHOD** -> items.components.chassis_components.SplineConfig._make (Runtime class dictionary)
- items.components.chassis_components.SplineConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.SplineConfig.lodDist (Runtime property descriptor)
- items.components.chassis_components.SplineConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.SplineConfig.trackPairs (Runtime property descriptor)
- items.components.chassis_components.SplineConfig - **DECLARES_METHOD** -> items.components.chassis_components.SplineConfig._replace (Runtime class dictionary)
- items.components.chassis_components.SplineConfig - **DECLARES_METHOD** -> items.components.chassis_components.SplineConfig._asdict (Runtime class dictionary)
- items.components.chassis_components.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items.components.chassis_components.ReflectionMetaclass - **DECLARES_METHOD** -> items.components.chassis_components.ReflectionMetaclass.mro (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackSplineParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackSplineParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackSplineParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackSplineParams._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackSplineParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackSplineParams.maxOffset (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackSplineParams.maxAmplitude (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackSplineParams.gravity (Runtime property descriptor)
- items.components.chassis_components.TrackSplineParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackSplineParams.thickness (Runtime property descriptor)
- items.components.chassis_components - **IMPORTS** -> items.components.path_builder (Runtime module namespace reference)
- items.components.chassis_components.WheelsConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.WheelsConfig - **DECLARES_METHOD** -> items.components.chassis_components.WheelsConfig._make (Runtime class dictionary)
- items.components.chassis_components.WheelsConfig - **DECLARES_METHOD** -> items.components.chassis_components.WheelsConfig._replace (Runtime class dictionary)
- items.components.chassis_components.WheelsConfig - **DECLARES_METHOD** -> items.components.chassis_components.WheelsConfig._asdict (Runtime class dictionary)
- items.components.chassis_components.WheelsConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelsConfig.groups (Runtime property descriptor)
- items.components.chassis_components.WheelsConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelsConfig.wheels (Runtime property descriptor)
- items.components.chassis_components.WheelGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.WheelGroup - **DECLARES_METHOD** -> items.components.chassis_components.WheelGroup._make (Runtime class dictionary)
- items.components.chassis_components.WheelGroup - **DECLARES_METHOD** -> items.components.chassis_components.WheelGroup._replace (Runtime class dictionary)
- items.components.chassis_components.WheelGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelGroup.startIndex (Runtime property descriptor)
- items.components.chassis_components.WheelGroup - **DECLARES_METHOD** -> items.components.chassis_components.WheelGroup._asdict (Runtime class dictionary)
- items.components.chassis_components.WheelGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelGroup.count (Runtime property descriptor)
- items.components.chassis_components.WheelGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelGroup.template (Runtime property descriptor)
- items.components.chassis_components.WheelGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelGroup.radius (Runtime property descriptor)
- items.components.chassis_components.WheelGroup - **DECLARES_PROPERTY** -> items.components.chassis_components.WheelGroup.isLeft (Runtime property descriptor)
- items.components.chassis_components.TrackPair - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackPair - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPair.breakMode (Runtime property descriptor)
- items.components.chassis_components.TrackPair - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPair.hitTester (Runtime property descriptor)
- items.components.chassis_components.TrackPair - **DECLARES_METHOD** -> items.components.chassis_components.TrackPair._make (Runtime class dictionary)
- items.components.chassis_components.TrackPair - **DECLARES_METHOD** -> items.components.chassis_components.TrackPair._replace (Runtime class dictionary)
- items.components.chassis_components.TrackPair - **DECLARES_METHOD** -> items.components.chassis_components.TrackPair._asdict (Runtime class dictionary)
- items.components.chassis_components.TrackPair - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPair.healthParams (Runtime property descriptor)
- items.components.chassis_components.TrackPair - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPair.materials (Runtime property descriptor)
- items.components.chassis_components.TrackPair - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackPair.hitTesterManager (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.LeveredSuspensionConfig.levers (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_METHOD** -> items.components.chassis_components.LeveredSuspensionConfig._make (Runtime class dictionary)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_METHOD** -> items.components.chassis_components.LeveredSuspensionConfig._replace (Runtime class dictionary)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_METHOD** -> items.components.chassis_components.LeveredSuspensionConfig._asdict (Runtime class dictionary)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.LeveredSuspensionConfig.activePostmortem (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.LeveredSuspensionConfig.lodSettings (Runtime property descriptor)
- items.components.chassis_components.LeveredSuspensionConfig - **DECLARES_PROPERTY** -> items.components.chassis_components.LeveredSuspensionConfig.interpolationSpeedMul (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.startNodeName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.minAngle (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.affectedWheelName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_METHOD** -> items.components.chassis_components.SuspensionLever._make (Runtime class dictionary)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.collisionSamplesCount (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_METHOD** -> items.components.chassis_components.SuspensionLever._replace (Runtime class dictionary)
- items.components.chassis_components.SuspensionLever - **DECLARES_METHOD** -> items.components.chassis_components.SuspensionLever._asdict (Runtime class dictionary)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.trackNodeName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.jointNodeName (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.maxAngle (Runtime property descriptor)
- items.components.chassis_components.SuspensionLever - **DECLARES_PROPERTY** -> items.components.chassis_components.SuspensionLever.hasLiftMode (Runtime property descriptor)
- items.components.chassis_components.TrackBasicVisualParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- items.components.chassis_components.TrackBasicVisualParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackBasicVisualParams._make (Runtime class dictionary)
- items.components.chassis_components.TrackBasicVisualParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackBasicVisualParams.trackPairs (Runtime property descriptor)
- items.components.chassis_components.TrackBasicVisualParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackBasicVisualParams._replace (Runtime class dictionary)
- items.components.chassis_components.TrackBasicVisualParams - **DECLARES_PROPERTY** -> items.components.chassis_components.TrackBasicVisualParams.lodDist (Runtime property descriptor)
- items.components.chassis_components.TrackBasicVisualParams - **DECLARES_METHOD** -> items.components.chassis_components.TrackBasicVisualParams._asdict (Runtime class dictionary)