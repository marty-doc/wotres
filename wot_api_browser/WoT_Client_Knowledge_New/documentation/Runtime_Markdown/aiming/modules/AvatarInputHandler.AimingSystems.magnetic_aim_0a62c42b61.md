# AvatarInputHandler.AimingSystems.magnetic_aim

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/AvatarInputHandler.AimingSystems.magnetic_aim
- **Objects:** 77
- **Updated:** 2026-12-02 10:56:37

## Objects

### AvatarInputHandler.AimingSystems.magnetic_aim

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/AimingSystems/magnetic_aim.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "MagneticAimSettings", 
    "Matrix", 
    "Vector3", 
    "_TargetVeh", 
    "absolute_import", 
    "chain", 
    "getVehiclePointsGen", 
    "getVisibilityCheckPointsGen", 
    "isVehicleVisibleFromCamera", 
    "magneticAimFindTarget", 
    "magneticAimProcessor", 
    "math", 
    "math_utils", 
    "namedtuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.MagneticAimSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "KEY_DELAY_SEC", 
    "MAGNETIC_ANGLE", 
    "getMagneticAngle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.MagneticAimSettings.getMagneticAngle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.MagneticAimSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

TargetVehicle(vehicleRef, dotResult, distance)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "distance", 
    "dotResult", 
    "vehicleRef"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new TargetVehicle object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new TargetVehicle object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh.distance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh.dotResult

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh.vehicleRef

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.chain"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.AimingSystems.magnetic_aim.chain"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.getVehiclePointsGen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.getVisibilityCheckPointsGen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.magnetic_aim.isVehicleVisibleFromCamera

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, aimCamera)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.magnetic_aim.magneticAimFindTarget

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.AimingSystems.magnetic_aim.magneticAimProcessor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (previousSimpleTarget=, previousMagneticTarget=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.AimingSystems.magnetic_aim.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.magnetic_aim.chain - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.chain.from_iterable (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.chain - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.chain.next (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.MagneticAimSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.magnetic_aim.MagneticAimSettings - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.MagneticAimSettings.getMagneticAngle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh.distance (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh.vehicleRef (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh._make (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh._replace (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **DECLARES_PROPERTY** -> AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh.dotResult (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh - **DECLARES_METHOD** -> AvatarInputHandler.AimingSystems.magnetic_aim._TargetVeh._asdict (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.magnetic_aim - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems.magnetic_aim - **IMPORTS** -> math (Runtime module namespace reference)