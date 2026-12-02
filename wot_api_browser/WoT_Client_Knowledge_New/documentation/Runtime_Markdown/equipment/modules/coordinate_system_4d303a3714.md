# coordinate_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/coordinate_system
- **Objects:** 61
- **Updated:** 2026-12-02 10:58:49

## Objects

### coordinate_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/coordinate_system.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ASSERT_EPS", 
    "AXIS_ALIGNED_DIRECTION", 
    "CoordinateSystem2D", 
    "Vector2", 
    "Vector3", 
    "absolute_import", 
    "getBoundsFromHullPoints", 
    "getSomeOrthogonalVector2"
  ]
}

**Additional Topics:** Platform and System Integration

### coordinate_system.ASSERT_EPS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.AXIS_ALIGNED_DIRECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

**Additional Topics:** Platform and System Integration

### coordinate_system.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bounds, dir)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.AXIS_ALIGNED_DIRECTION.toVector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.CoordinateSystem2D

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "invTransform", 
    "transform", 
    "translateByTransformedVector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### coordinate_system.CoordinateSystem2D.invTransform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transformedPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.CoordinateSystem2D"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.CoordinateSystem2D.transform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.CoordinateSystem2D"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.CoordinateSystem2D.translateByTransformedVector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, point, transformedVector)

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.CoordinateSystem2D"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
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
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration, Store and Purchases

### coordinate_system.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Controls and Input, Platform and System Integration

### coordinate_system.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Controls and Input, Platform and System Integration

### coordinate_system.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration, Store and Purchases

### coordinate_system.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector2"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3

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

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration, Store and Purchases

### coordinate_system.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Controls and Input, Platform and System Integration

### coordinate_system.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Controls and Input, Platform and System Integration

### coordinate_system.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration, Store and Purchases

### coordinate_system.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector3"
}

**Additional Topics:** Platform and System Integration

### coordinate_system.getBoundsFromHullPoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hullPoints)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### coordinate_system.getSomeOrthogonalVector2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vector)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

## Relationships

- coordinate_system.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.set (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.flatDistTo (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.distTo (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.pitch (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.distSqrTo (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.cross2D (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.scale (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.angle (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.setVector (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.yaw (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.getVector (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.isZero (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.lengthSquared (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.tuple (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.normalise (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.setPitchYaw (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.isReference (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.z (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.list (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.signedAngle (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.flatDistSqrTo (Runtime class dictionary)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.length (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.y (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_PROPERTY** -> coordinate_system.Vector3.x (Runtime property descriptor)
- coordinate_system.Vector3 - **DECLARES_METHOD** -> coordinate_system.Vector3.dot (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- coordinate_system.CoordinateSystem2D - **DECLARES_METHOD** -> coordinate_system.CoordinateSystem2D.translateByTransformedVector (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D - **DECLARES_METHOD** -> coordinate_system.CoordinateSystem2D.invTransform (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D - **DECLARES_METHOD** -> coordinate_system.CoordinateSystem2D.transform (Runtime class dictionary)
- coordinate_system.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.set (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.flatDistTo (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_PROPERTY** -> coordinate_system.Vector2.y (Runtime property descriptor)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.tuple (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_PROPERTY** -> coordinate_system.Vector2.length (Runtime property descriptor)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.normalise (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_PROPERTY** -> coordinate_system.Vector2.lengthSquared (Runtime property descriptor)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.distSqrTo (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.distTo (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_PROPERTY** -> coordinate_system.Vector2.x (Runtime property descriptor)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.angle (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_PROPERTY** -> coordinate_system.Vector2.isReference (Runtime property descriptor)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.cross2D (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.getVector (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.scale (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.setVector (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.list (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.setPitchYaw (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.signedAngle (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.flatDistSqrTo (Runtime class dictionary)
- coordinate_system.Vector2 - **DECLARES_METHOD** -> coordinate_system.Vector2.dot (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> coordinate_system.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION - **DECLARES_METHOD** -> coordinate_system.AXIS_ALIGNED_DIRECTION.toVector (Runtime class dictionary)