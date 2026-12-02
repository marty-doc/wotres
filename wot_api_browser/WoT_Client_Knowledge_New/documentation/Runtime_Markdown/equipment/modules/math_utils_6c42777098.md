# math_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/math_utils
- **Objects:** 124
- **Updated:** 2026-12-02 11:21:43

## Objects

### math_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/math_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "Easing", 
    "FIRFilter", 
    "LowPassFilter", 
    "Math", 
    "MatrixProviders", 
    "RandomVectors", 
    "RangeFilter", 
    "SMAFilter", 
    "T", 
    "Vector2", 
    "Vector3", 
    "VectorConstant", 
    "absolute_import", 
    "almostEqual", 
    "almostZero", 
    "clamp", 
    "clamp01", 
    "clampVector3", 
    "clampVectorLength", 
    "createIdentityMatrix", 
    "createRTMatrix", 
    "createRotationMatrix", 
    "createSRTMatrix", 
    "createTranslationMatrix", 
    "division", 
    "easeInCirc", 
    "easeInCubic", 
    "easeInExpo", 
    "easeInOutCirc", 
    "easeInOutCubic", 
    "easeInOutExpo", 
    "easeInOutQuad", 
    "easeInOutQuart", 
    "easeInOutQuint", 
    "easeInOutSine", 
    "easeInQuad", 
    "easeInQuart", 
    "easeInQuint", 
    "easeInSine", 
    "easeOutCirc", 
    "easeOutCubic", 
    "easeOutExpo", 
    "easeOutQuad", 
    "easeOutQuart", 
    "easeOutQuint", 
    "easeOutSine", 
    "extendBoundingBox", 
    "getCenterFromBox", 
    "lerp", 
    "linearTween", 
    "math", 
    "matrixScale", 
    "random", 
    "reduceTo2PI", 
    "reduceToPI", 
    "setTranslation", 
    "squareIn", 
    "squareInOut", 
    "squareOut", 
    "typing", 
    "xrange"
  ]
}

### math_utils.Easing

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "a", 
    "b", 
    "exponentialEasing", 
    "linearEasing", 
    "reset", 
    "squareEasing", 
    "squareEasingInOut", 
    "stopped", 
    "t", 
    "update", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.Easing.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.exponentialEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (start, end, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.linearEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, a, b, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.squareEasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.squareEasingInOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (start, end, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.t

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.FIRFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.FIRFilter.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.FIRFilter"
}

### math_utils.FIRFilter.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.FIRFilter"
}

### math_utils.LowPassFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.LowPassFilter.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.LowPassFilter"
}

### math_utils.LowPassFilter.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.LowPassFilter"
}

### math_utils.MatrixProviders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "product"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.MatrixProviders.product

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.MatrixProviders"
}

**Additional Topics:** Store and Purchases

### math_utils.RandomVectors

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "random2", 
    "random3", 
    "random3Flat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.RandomVectors.random2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (magnitude=1.0, randomGenerator=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.RandomVectors"
}

### math_utils.RandomVectors.random3

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (magnitude=1.0, randomGenerator=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.RandomVectors"
}

### math_utils.RandomVectors.random3Flat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (magnitude=1.0, randomGenerator=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.RandomVectors"
}

### math_utils.RangeFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "add", 
    "reset", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.RangeFilter.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.RangeFilter"
}

### math_utils.RangeFilter.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.RangeFilter"
}

### math_utils.RangeFilter.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.RangeFilter"
}

### math_utils.SMAFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "math_utils.FIRFilter"
  ]
}

### math_utils.T

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.Vector2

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

### math_utils.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

**Additional Topics:** Store and Purchases

### math_utils.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

**Additional Topics:** Controls and Input

### math_utils.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

**Additional Topics:** Controls and Input

### math_utils.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

**Additional Topics:** Store and Purchases

### math_utils.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector3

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

### math_utils.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

**Additional Topics:** Store and Purchases

### math_utils.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

**Additional Topics:** Controls and Input

### math_utils.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

**Additional Topics:** Controls and Input

### math_utils.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

**Additional Topics:** Store and Purchases

### math_utils.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.VectorConstant

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Vector2I", 
    "Vector2J", 
    "Vector2One", 
    "Vector2Zero", 
    "Vector3I", 
    "Vector3J", 
    "Vector3K", 
    "Vector3One", 
    "Vector3Zero", 
    "Vector4I", 
    "Vector4J", 
    "Vector4L", 
    "Vector4One", 
    "Vector4Zero"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.almostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.almostZero

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.clamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.clamp01

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.clampVector3

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minVal, maxVal, val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.clampVectorLength

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minLength, maxLength, vector)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.createIdentityMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components

### math_utils.createRTMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rotation, translation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.createRotationMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rotation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.createSRTMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scale, rotation, translation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.createTranslationMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (translation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### math_utils.easeInCirc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInCubic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInExpo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutCirc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutCubic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutExpo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutQuad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutQuart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutQuint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInOutSine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInQuad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInQuart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInQuint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeInSine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutCirc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutCubic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutExpo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutQuad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutQuart

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutQuint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.easeOutSine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.extendBoundingBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.getCenterFromBox

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aabb)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.lerp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.linearTween

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t, c, d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.matrixScale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vector, scaleCoeff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.reduceTo2PI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inAngle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.reduceToPI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inAngle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.setTranslation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (matrix, translation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### math_utils.squareIn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.squareInOut

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.squareOut

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b, t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### math_utils.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- math_utils.SMAFilter - **INHERITS** -> math_utils.FIRFilter (Runtime class __bases__)
- math_utils.RangeFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.RangeFilter - **DECLARES_METHOD** -> math_utils.RangeFilter.reset (Runtime class dictionary)
- math_utils.RangeFilter - **DECLARES_METHOD** -> math_utils.RangeFilter.add (Runtime class dictionary)
- math_utils.RangeFilter - **DECLARES_PROPERTY** -> math_utils.RangeFilter.value (Runtime property descriptor)
- math_utils.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.set (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.flatDistTo (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_PROPERTY** -> math_utils.Vector2.y (Runtime property descriptor)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.tuple (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_PROPERTY** -> math_utils.Vector2.length (Runtime property descriptor)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.normalise (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_PROPERTY** -> math_utils.Vector2.lengthSquared (Runtime property descriptor)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.distSqrTo (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.distTo (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_PROPERTY** -> math_utils.Vector2.x (Runtime property descriptor)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.angle (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_PROPERTY** -> math_utils.Vector2.isReference (Runtime property descriptor)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.cross2D (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.getVector (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.scale (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.setVector (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.list (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.setPitchYaw (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.signedAngle (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.flatDistSqrTo (Runtime class dictionary)
- math_utils.Vector2 - **DECLARES_METHOD** -> math_utils.Vector2.dot (Runtime class dictionary)
- math_utils.Easing - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.Easing - **DECLARES_PROPERTY** -> math_utils.Easing.a (Runtime property descriptor)
- math_utils.Easing - **DECLARES_METHOD** -> math_utils.Easing.linearEasing (Runtime class dictionary)
- math_utils.Easing - **DECLARES_PROPERTY** -> math_utils.Easing.b (Runtime property descriptor)
- math_utils.Easing - **DECLARES_METHOD** -> math_utils.Easing.exponentialEasing (Runtime class dictionary)
- math_utils.Easing - **DECLARES_METHOD** -> math_utils.Easing.update (Runtime class dictionary)
- math_utils.Easing - **DECLARES_PROPERTY** -> math_utils.Easing.value (Runtime property descriptor)
- math_utils.Easing - **DECLARES_METHOD** -> math_utils.Easing.reset (Runtime class dictionary)
- math_utils.Easing - **DECLARES_METHOD** -> math_utils.Easing.squareEasing (Runtime class dictionary)
- math_utils.Easing - **DECLARES_METHOD** -> math_utils.Easing.squareEasingInOut (Runtime class dictionary)
- math_utils.Easing - **DECLARES_PROPERTY** -> math_utils.Easing.stopped (Runtime property descriptor)
- math_utils.Easing - **DECLARES_PROPERTY** -> math_utils.Easing.t (Runtime property descriptor)
- math_utils.RandomVectors - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.RandomVectors - **DECLARES_METHOD** -> math_utils.RandomVectors.random2 (Runtime class dictionary)
- math_utils.RandomVectors - **DECLARES_METHOD** -> math_utils.RandomVectors.random3 (Runtime class dictionary)
- math_utils.RandomVectors - **DECLARES_METHOD** -> math_utils.RandomVectors.random3Flat (Runtime class dictionary)
- math_utils - **IMPORTS** -> Math (Runtime module namespace reference)
- math_utils.FIRFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.FIRFilter - **DECLARES_METHOD** -> math_utils.FIRFilter.reset (Runtime class dictionary)
- math_utils.FIRFilter - **DECLARES_METHOD** -> math_utils.FIRFilter.add (Runtime class dictionary)
- math_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- math_utils - **IMPORTS** -> math (Runtime module namespace reference)
- math_utils.LowPassFilter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.LowPassFilter - **DECLARES_METHOD** -> math_utils.LowPassFilter.reset (Runtime class dictionary)
- math_utils.LowPassFilter - **DECLARES_METHOD** -> math_utils.LowPassFilter.add (Runtime class dictionary)
- math_utils.MatrixProviders - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils.MatrixProviders - **DECLARES_METHOD** -> math_utils.MatrixProviders.product (Runtime class dictionary)
- math_utils.VectorConstant - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- math_utils - **IMPORTS** -> random (Runtime module namespace reference)
- math_utils.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.set (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.flatDistTo (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.distTo (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.pitch (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.distSqrTo (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.cross2D (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.scale (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.angle (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.setVector (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.yaw (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.getVector (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.isZero (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.lengthSquared (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.tuple (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.normalise (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.setPitchYaw (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.isReference (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.z (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.list (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.signedAngle (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.flatDistSqrTo (Runtime class dictionary)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.length (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.y (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_PROPERTY** -> math_utils.Vector3.x (Runtime property descriptor)
- math_utils.Vector3 - **DECLARES_METHOD** -> math_utils.Vector3.dot (Runtime class dictionary)