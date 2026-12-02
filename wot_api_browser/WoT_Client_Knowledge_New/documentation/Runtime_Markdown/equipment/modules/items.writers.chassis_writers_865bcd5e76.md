# items.writers.chassis_writers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items.writers.chassis_writers
- **Objects:** 36
- **Updated:** 2026-12-02 11:20:21

## Objects

### items.writers.chassis_writers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/writers/chassis_writers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ResMgr", 
    "Vector3", 
    "_xml", 
    "absolute_import", 
    "shared_writers", 
    "viewitems", 
    "writeGroundNodes", 
    "writeMudEffect", 
    "writeSplineDesc", 
    "writeTraces", 
    "writeTrackBasicParams", 
    "writeTrackNodes", 
    "writeTrackSplineParams", 
    "writeWheelsAndGroups"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Store and Purchases, Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Controls and Input, Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Controls and Input, Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Store and Purchases, Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### items.writers.chassis_writers.writeGroundNodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groups, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, XML and Game Configuration

### items.writers.chassis_writers.writeMudEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (effect, cache, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Vehicle Physics and Movement

### items.writers.chassis_writers.writeSplineDesc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (splineDesc, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.writeTraces

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (traces, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.writeTrackBasicParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (trackBasicParams, section, cache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.writeTrackNodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nodes, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, XML and Game Configuration

### items.writers.chassis_writers.writeTrackSplineParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (trackSplineParams, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items.writers.chassis_writers.writeWheelsAndGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wheelsConfig, section, materialData, chassisName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

## Relationships

- items.writers.chassis_writers.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.set (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.flatDistTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.distTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.pitch (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.distSqrTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.cross2D (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.scale (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.angle (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.setVector (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.yaw (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.getVector (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.isZero (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.lengthSquared (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.tuple (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.normalise (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.setPitchYaw (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.isReference (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.z (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.list (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.signedAngle (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.length (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.y (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_PROPERTY** -> items.writers.chassis_writers.Vector3.x (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 - **DECLARES_METHOD** -> items.writers.chassis_writers.Vector3.dot (Runtime class dictionary)
- items.writers.chassis_writers - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items.writers.chassis_writers - **IMPORTS** -> items._xml (Runtime module namespace reference)
- items.writers.chassis_writers - **IMPORTS** -> items.writers.shared_writers (Runtime module namespace reference)