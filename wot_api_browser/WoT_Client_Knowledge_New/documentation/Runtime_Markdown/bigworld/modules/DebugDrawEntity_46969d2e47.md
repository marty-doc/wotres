# DebugDrawEntity

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** BigWorld Engine
- **Identifier:** REPL://module/DebugDrawEntity
- **Objects:** 80
- **Updated:** 2026-12-02 10:56:49

## Objects

### DebugDrawEntity

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/DebugDrawEntity.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "DebugDrawEntity", 
    "GUI", 
    "Matrix", 
    "Vector3", 
    "absolute_import", 
    "defaultdict", 
    "math_utils", 
    "viewvalues", 
    "xrange"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### DebugDrawEntity.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### DebugDrawEntity.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### DebugDrawEntity.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### DebugDrawEntity.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### DebugDrawEntity.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### DebugDrawEntity.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### DebugDrawEntity.DebugDrawEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "BOX_MODEL", 
    "SPHERE_MODEL", 
    "_DebugDrawEntity__create3DText", 
    "_DebugDrawEntity__createBox", 
    "_DebugDrawEntity__createDirectedLine", 
    "_DebugDrawEntity__createSphere", 
    "_DebugDrawEntity__getModel", 
    "_DebugDrawEntity__update", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_drawObjects"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__create3DText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, text, color, textSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, rotation, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createDirectedLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointA, pointB, width)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createSphere

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, radius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.DebugDrawEntity.set_drawObjects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### DebugDrawEntity.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Logging and Diagnostics

### DebugDrawEntity.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### DebugDrawEntity.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Logging and Diagnostics

### DebugDrawEntity.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Logging and Diagnostics

### DebugDrawEntity.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### DebugDrawEntity.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Logging and Diagnostics

### DebugDrawEntity.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Controls and Input, Logging and Diagnostics

### DebugDrawEntity.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### DebugDrawEntity.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "DebugDrawEntity.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### DebugDrawEntity.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### DebugDrawEntity.xrange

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

## Relationships

- DebugDrawEntity.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- DebugDrawEntity.defaultdict - **DECLARES_METHOD** -> DebugDrawEntity.defaultdict.copy (Runtime class dictionary)
- DebugDrawEntity.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.preMultiply (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.perspectiveProjection (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.set (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.get (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.applyVector (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setElement (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setScale (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.applyToAxis (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.postMultiply (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.lookAt (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.invertOrthonormal (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.pitch (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.translation (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.yaw (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setRotateY (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setRotateX (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setTranslate (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setRotateZ (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.applyToOrigin (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.orthogonalProjection (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.scale (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.applyV4Point (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.getElement (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setRotateYPR (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.roll (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.invert (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.determinant (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setZero (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.applyPoint (Runtime class dictionary)
- DebugDrawEntity.Matrix - **DECLARES_PROPERTY** -> DebugDrawEntity.Matrix.isMirrored (Runtime property descriptor)
- DebugDrawEntity.Matrix - **DECLARES_METHOD** -> DebugDrawEntity.Matrix.setIdentity (Runtime class dictionary)
- DebugDrawEntity.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DebugDrawEntity.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.set (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.flatDistTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.distTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.pitch (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.distSqrTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.cross2D (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.scale (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.angle (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.setVector (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.yaw (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.getVector (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.isZero (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.lengthSquared (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.tuple (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.normalise (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.setPitchYaw (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.isReference (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.z (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.list (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.signedAngle (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.flatDistSqrTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.length (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.y (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_PROPERTY** -> DebugDrawEntity.Vector3.x (Runtime property descriptor)
- DebugDrawEntity.Vector3 - **DECLARES_METHOD** -> DebugDrawEntity.Vector3.dot (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- DebugDrawEntity.CallbackDelayer - **DECLARES_METHOD** -> DebugDrawEntity.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer - **DECLARES_METHOD** -> DebugDrawEntity.CallbackDelayer.delayCallback (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer - **DECLARES_METHOD** -> DebugDrawEntity.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer - **DECLARES_METHOD** -> DebugDrawEntity.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer - **DECLARES_METHOD** -> DebugDrawEntity.CallbackDelayer.destroy (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer - **DECLARES_METHOD** -> DebugDrawEntity.CallbackDelayer.stopCallback (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__getModel (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createBox (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createSphere (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity.onEnterWorld (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__create3DText (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__update (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createDirectedLine (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity.onLeaveWorld (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity - **DECLARES_METHOD** -> DebugDrawEntity.DebugDrawEntity.set_drawObjects (Runtime class dictionary)
- DebugDrawEntity - **IMPORTS** -> math_utils (Runtime module namespace reference)
- DebugDrawEntity - **IMPORTS** -> GUI (Runtime module namespace reference)
- DebugDrawEntity - **IMPORTS** -> BigWorld (Runtime module namespace reference)