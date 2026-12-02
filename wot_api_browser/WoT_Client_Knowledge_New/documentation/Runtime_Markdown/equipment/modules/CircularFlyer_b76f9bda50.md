# CircularFlyer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/CircularFlyer
- **Objects:** 65
- **Updated:** 2026-12-02 10:56:45

## Objects

### CircularFlyer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/CircularFlyer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "CircularFlyer", 
    "LOG_CURRENT_EXCEPTION", 
    "Matrix", 
    "SoundGroups", 
    "Vector3", 
    "absolute_import", 
    "division", 
    "makeCallbackWeak", 
    "math"
  ]
}

### CircularFlyer.CircularFlyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CircularFlyer__clear", 
    "_CircularFlyer__onResourcesLoaded", 
    "_CircularFlyer__update"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### CircularFlyer.CircularFlyer._CircularFlyer__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.CircularFlyer"
}

### CircularFlyer.CircularFlyer._CircularFlyer__onResourcesLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceRefs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.CircularFlyer"
}

**Additional Topics:** Resources and Configuration

### CircularFlyer.CircularFlyer._CircularFlyer__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.CircularFlyer"
}

### CircularFlyer.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### CircularFlyer.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### CircularFlyer.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

**Additional Topics:** Entities and Components, User Interface

### CircularFlyer.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

**Additional Topics:** Localization and Text

### CircularFlyer.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

**Additional Topics:** User Interface

### CircularFlyer.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### CircularFlyer.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

**Additional Topics:** Localization and Text

### CircularFlyer.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CircularFlyer.Matrix"
}

**Additional Topics:** Localization and Text

### CircularFlyer.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Matrix"
}

### CircularFlyer.Vector3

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

### CircularFlyer.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

**Additional Topics:** Store and Purchases

### CircularFlyer.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

**Additional Topics:** Controls and Input

### CircularFlyer.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

**Additional Topics:** Controls and Input

### CircularFlyer.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

**Additional Topics:** Store and Purchases

### CircularFlyer.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "CircularFlyer.Vector3"
}

### CircularFlyer.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

## Relationships

- CircularFlyer.CircularFlyer - **INHERITS** -> BigWorld.UserDataObject (Runtime class __bases__)
- CircularFlyer.CircularFlyer - **DECLARES_METHOD** -> CircularFlyer.CircularFlyer._CircularFlyer__onResourcesLoaded (Runtime class dictionary)
- CircularFlyer.CircularFlyer - **DECLARES_METHOD** -> CircularFlyer.CircularFlyer._CircularFlyer__clear (Runtime class dictionary)
- CircularFlyer.CircularFlyer - **DECLARES_METHOD** -> CircularFlyer.CircularFlyer._CircularFlyer__update (Runtime class dictionary)
- CircularFlyer.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.preMultiply (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.perspectiveProjection (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.set (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.get (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.applyVector (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setElement (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setScale (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.applyToAxis (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.postMultiply (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.lookAt (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.invertOrthonormal (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.pitch (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.translation (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.yaw (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setRotateY (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setRotateX (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setTranslate (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setRotateZ (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.applyToOrigin (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.orthogonalProjection (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.scale (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.applyV4Point (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.getElement (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setRotateYPR (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.roll (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.invert (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.determinant (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setZero (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.applyPoint (Runtime class dictionary)
- CircularFlyer.Matrix - **DECLARES_PROPERTY** -> CircularFlyer.Matrix.isMirrored (Runtime property descriptor)
- CircularFlyer.Matrix - **DECLARES_METHOD** -> CircularFlyer.Matrix.setIdentity (Runtime class dictionary)
- CircularFlyer.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.set (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.flatDistTo (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.distTo (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.pitch (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.distSqrTo (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.cross2D (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.scale (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.angle (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.setVector (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.yaw (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.getVector (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.isZero (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.lengthSquared (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.tuple (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.normalise (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.setPitchYaw (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.isReference (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.z (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.list (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.signedAngle (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.flatDistSqrTo (Runtime class dictionary)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.length (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.y (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_PROPERTY** -> CircularFlyer.Vector3.x (Runtime property descriptor)
- CircularFlyer.Vector3 - **DECLARES_METHOD** -> CircularFlyer.Vector3.dot (Runtime class dictionary)
- CircularFlyer - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- CircularFlyer - **IMPORTS** -> AnimationSequence (Runtime module namespace reference)
- CircularFlyer - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- CircularFlyer - **IMPORTS** -> math (Runtime module namespace reference)