# Math

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/Math
- **Objects:** 249
- **Updated:** 2026-12-02 10:57:00

## Objects

### Math

- Type: module
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "FIRFilter", 
    "IFilter", 
    "Matrix", 
    "MatrixAnimation", 
    "MatrixInverse", 
    "MatrixKeyframeVector", 
    "MatrixProduct", 
    "MatrixProvider", 
    "OBB", 
    "Plane", 
    "PyCompoundOscillator", 
    "PyNoiseOscillator", 
    "PyOscillator", 
    "PyRandomNoiseOscillatorFlat", 
    "PyRandomNoiseOscillatorSpherical", 
    "RangeFilter", 
    "SMAFilter", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "Vector4Animation", 
    "Vector4Basic", 
    "Vector4Combiner", 
    "Vector4Distance", 
    "Vector4LFO", 
    "Vector4MatrixAdaptor", 
    "Vector4Morph", 
    "Vector4Product", 
    "Vector4Provider", 
    "Vector4Shader", 
    "Vector4Swizzle", 
    "Vector4Translation", 
    "VectorKeyframe", 
    "WGAdaptiveMatrixProvider", 
    "WGBoundMatrixProvider", 
    "WGClampMP", 
    "WGCombinedMP", 
    "WGInverseTransform", 
    "WGRelatedToTargetMP", 
    "WGReplayAwaredSmoothTranslationOnlyMP", 
    "WGSmoothTranslationOnlyMP", 
    "WGStrategicAreaViewMP", 
    "WGTerrainMP", 
    "WGTranslationOnlyMP", 
    "WGYawOnlyTransform", 
    "calcHullAngle", 
    "clampVector2Length", 
    "clampVector3", 
    "clampVector3Length", 
    "clampVector4Length", 
    "createIdentityMatrix", 
    "createRTMatrix", 
    "createRotationMatrix", 
    "createSRTMatrix", 
    "createTranslationMatrix", 
    "createVectorRotationMatrix", 
    "getZoneIdFromPosition", 
    "matrixScale", 
    "slerp"
  ]
}

### Math.FIRFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "reset", 
    "value"
  ], 
  "bases": [
    "Math.IFilter"
  ]
}

### Math.FIRFilter.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

add(self: Math.FIRFilter, arg0: Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.FIRFilter"
}

### Math.FIRFilter.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: Math.FIRFilter) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.FIRFilter"
}

### Math.FIRFilter.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.FIRFilter"
}

### Math.IFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Matrix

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

### Math.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

**Additional Topics:** Entities and Components, User Interface

### Math.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

**Additional Topics:** Localization and Text

### Math.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

**Additional Topics:** User Interface

### Math.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Math.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

**Additional Topics:** Localization and Text

### Math.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Matrix"
}

### Math.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Matrix"
}

**Additional Topics:** Localization and Text

### Math.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.MatrixAnimation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "keyframes", 
    "loop", 
    "time"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Animation

### Math.MatrixAnimation.keyframes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixAnimation"
}

**Additional Topics:** Animation

### Math.MatrixAnimation.loop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixAnimation"
}

**Additional Topics:** Animation

### Math.MatrixAnimation.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixAnimation"
}

**Additional Topics:** Animation

### Math.MatrixInverse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.MatrixInverse.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixInverse"
}

### Math.MatrixKeyframeVector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "back", 
    "pop_back", 
    "push_back"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.MatrixKeyframeVector.back

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

back(self: List[Tuple[float, Math.MatrixProvider]]) -> Tuple[float, Math.MatrixProvider]

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.MatrixKeyframeVector"
}

### Math.MatrixKeyframeVector.pop_back

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop_back(self: List[Tuple[float, Math.MatrixProvider]]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.MatrixKeyframeVector"
}

### Math.MatrixKeyframeVector.push_back

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

push_back(self: List[Tuple[float, Math.MatrixProvider]], arg0: Tuple[float, Math.MatrixProvider]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.MatrixKeyframeVector"
}

### Math.MatrixProduct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Store and Purchases

### Math.MatrixProduct.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixProduct"
}

**Additional Topics:** Store and Purchases

### Math.MatrixProduct.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixProduct"
}

**Additional Topics:** Store and Purchases

### Math.MatrixProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.OBB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "matrix"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.OBB.matrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.OBB"
}

### Math.Plane

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "init", 
    "intersectRay"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Plane.init

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

init(self: Math.Plane, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method initialises the Plane

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Plane"
}

### Math.Plane.intersectRay

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

intersectRay(self: Math.Plane, arg0: Vector3, arg1: Vector3) -> Vector3

This method finds an intersection between a ray from source to dest and the plane

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Plane"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### Math.PyCompoundOscillator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.PyNoiseOscillator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.PyOscillator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "applyImpulse", 
    "constraints", 
    "deviation", 
    "externalForce", 
    "reset", 
    "update", 
    "velocity"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.PyOscillator.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyImpulse(self: Math.PyOscillator, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.constraints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.deviation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.externalForce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: Math.PyOscillator) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: Math.PyOscillator, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.velocity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyRandomNoiseOscillatorFlat

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.PyRandomNoiseOscillatorSpherical

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.RangeFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "add", 
    "maxLength", 
    "reset", 
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.RangeFilter.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

add(self: Math.RangeFilter, arg0: Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.RangeFilter"
}

### Math.RangeFilter.maxLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.RangeFilter"
}

### Math.RangeFilter.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: Math.RangeFilter) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.RangeFilter"
}

### Math.RangeFilter.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.RangeFilter"
}

### Math.SMAFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "reset", 
    "value"
  ], 
  "bases": [
    "Math.FIRFilter"
  ]
}

### Math.SMAFilter.add

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

add(self: Math.SMAFilter, arg0: Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.SMAFilter"
}

### Math.SMAFilter.reset

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reset(self: Math.SMAFilter) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.SMAFilter"
}

### Math.SMAFilter.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.SMAFilter"
}

### Math.Vector2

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

### Math.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

**Additional Topics:** Store and Purchases

### Math.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

**Additional Topics:** Controls and Input

### Math.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

**Additional Topics:** Controls and Input

### Math.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

**Additional Topics:** Store and Purchases

### Math.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector2"
}

### Math.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector2"
}

### Math.Vector3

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

### Math.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

**Additional Topics:** Store and Purchases

### Math.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

**Additional Topics:** Controls and Input

### Math.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

**Additional Topics:** Controls and Input

### Math.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

**Additional Topics:** Store and Purchases

### Math.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector3"
}

### Math.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector3"
}

### Math.Vector4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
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
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

**Additional Topics:** Store and Purchases

### Math.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

**Additional Topics:** Controls and Input

### Math.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

**Additional Topics:** Controls and Input

### Math.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

**Additional Topics:** Store and Purchases

### Math.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4"
}

### Math.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4Animation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "duration", 
    "keyframes", 
    "time"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

**Additional Topics:** Animation

### Math.Vector4Animation.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Animation"
}

**Additional Topics:** Animation

### Math.Vector4Animation.keyframes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Animation"
}

**Additional Topics:** Animation

### Math.Vector4Animation.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Animation"
}

**Additional Topics:** Animation

### Math.Vector4Basic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Basic.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Basic"
}

### Math.Vector4Combiner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ADD", 
    "DIVIDE", 
    "DOT", 
    "Fn", 
    "MAX", 
    "MIN", 
    "MULTIPLY", 
    "SUBTRACT", 
    "a", 
    "b", 
    "fn"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Combiner.Fn

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  ADD

  DIVIDE

  MIN

  MULTIPLY

  MAX

  SUBTRACT

  DOT

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Combiner.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Combiner.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Combiner.fn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Distance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Distance.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Distance"
}

### Math.Vector4Distance.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Distance"
}

### Math.Vector4LFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "SAWTOOTH", 
    "SINE", 
    "SQUARE", 
    "TRIANGLE", 
    "Waveform", 
    "amplitude", 
    "period", 
    "phase", 
    "time", 
    "waveform"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4LFO.Waveform

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  SINE

  TRIANGLE

  SQUARE

  SAWTOOTH

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.amplitude

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.period

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.phase

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.waveform

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4MatrixAdaptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "STYLE_LOOKAT", 
    "STYLE_LOOKAT_SCALEZ", 
    "STYLE_XYZ_SCALE", 
    "STYLE_XY_SCALE", 
    "STYLE_X_ROTATE", 
    "STYLE_Y_ROTATE", 
    "STYLE_Z_ROTATE", 
    "Style", 
    "position", 
    "source", 
    "style"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.Vector4MatrixAdaptor.Style

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  STYLE_Y_ROTATE

  STYLE_X_ROTATE

  STYLE_LOOKAT

  STYLE_LOOKAT_SCALEZ

  STYLE_Z_ROTATE

  STYLE_XY_SCALE

  STYLE_XYZ_SCALE

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4MatrixAdaptor"
}

**Additional Topics:** Vehicle Customization

### Math.Vector4MatrixAdaptor.position

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4MatrixAdaptor"
}

### Math.Vector4MatrixAdaptor.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4MatrixAdaptor"
}

### Math.Vector4MatrixAdaptor.style

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4MatrixAdaptor"
}

**Additional Topics:** Vehicle Customization

### Math.Vector4Morph

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "duration", 
    "target", 
    "time"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Morph.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Morph"
}

### Math.Vector4Morph.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Morph"
}

### Math.Vector4Morph.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Morph"
}

### Math.Vector4Product

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

**Additional Topics:** Store and Purchases

### Math.Vector4Product.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Product"
}

**Additional Topics:** Store and Purchases

### Math.Vector4Product.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Product"
}

**Additional Topics:** Store and Purchases

### Math.Vector4Provider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Vector4Provider.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4Provider"
}

### Math.Vector4Shader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "OP_ADD", 
    "OP_BIAS", 
    "OP_COMPLEMENT", 
    "OP_DIVIDE", 
    "OP_DOT", 
    "OP_MAX", 
    "OP_MIN", 
    "OP_MOVE", 
    "OP_MULTIPLY", 
    "OP_RECIPROCAL", 
    "OP_SGE", 
    "OP_SLT", 
    "OP_SUBTRACT", 
    "Op", 
    "addOp", 
    "getRegister"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

**Additional Topics:** Graphics and Rendering

### Math.Vector4Shader.Op

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Members:

  OP_DIVIDE

  OP_MULTIPLY

  OP_MAX

  OP_BIAS

  OP_RECIPROCAL

  OP_MIN

  OP_ADD

  OP_MOVE

  OP_SGE

  OP_DOT

  OP_COMPLEMENT

  OP_SUBTRACT

  OP_SLT

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4Shader"
}

**Additional Topics:** Graphics and Rendering

### Math.Vector4Shader.addOp

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addOp(self: Math.Vector4Shader, arg0: int, arg1: Math.Vector4Provider, arg2: Math.Vector4Provider, arg3: Math.Vector4Provider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4Shader"
}

**Additional Topics:** Graphics and Rendering

### Math.Vector4Shader.getRegister

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getRegister(arg0: int) -> Math.Vector4Provider

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.Vector4Shader"
}

**Additional Topics:** Graphics and Rendering

### Math.Vector4Swizzle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Swizzle.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Swizzle.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Swizzle.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Swizzle.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Translation

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

**Additional Topics:** Localization and Text

### Math.Vector4Translation.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Translation"
}

**Additional Topics:** Localization and Text

### Math.VectorKeyframe

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "append", 
    "clear", 
    "count", 
    "extend", 
    "insert", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.VectorKeyframe.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> None

Add an item to the end of the list

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.VectorKeyframe.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

clear(self: List[Tuple[float, Math.Vector4Provider]]) -> None

Clear the contents

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.VectorKeyframe.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> int

Return the number of times ``x`` appears in the list

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.VectorKeyframe.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(*args, **kwargs)
Overloaded function.

1. extend(self: List[Tuple[float, Math.Vector4Provider]], L: List[Tuple[float, Math.Vector4Provider]]) -> None

Extend the list by appending all the items in the given list

2. extend(self: List[Tuple[float, Math.Vector4Provider]], L: iterable) -> None

Extend the list by appending all the items in the given list

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.VectorKeyframe.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(self: List[Tuple[float, Math.Vector4Provider]], i: int, x: Tuple[float, Math.Vector4Provider]) -> None

Insert an item at a given position.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.VectorKeyframe.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop(*args, **kwargs)
Overloaded function.

1. pop(self: List[Tuple[float, Math.Vector4Provider]]) -> Tuple[float, Math.Vector4Provider]

Remove and return the last item

2. pop(self: List[Tuple[float, Math.Vector4Provider]], i: int) -> Tuple[float, Math.Vector4Provider]

Remove and return the item at index ``i``

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.VectorKeyframe.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.VectorKeyframe"
}

### Math.WGAdaptiveMatrixProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "setStaticTransform", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGAdaptiveMatrixProvider.setStaticTransform

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setStaticTransform(self: Math.WGAdaptiveMatrixProvider, arg0: Math.MatrixProvider) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.WGAdaptiveMatrixProvider"
}

### Math.WGAdaptiveMatrixProvider.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGAdaptiveMatrixProvider"
}

### Math.WGBoundMatrixProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "maxBound", 
    "minBound", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGBoundMatrixProvider.maxBound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGBoundMatrixProvider"
}

### Math.WGBoundMatrixProvider.minBound

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGBoundMatrixProvider"
}

### Math.WGBoundMatrixProvider.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGBoundMatrixProvider"
}

### Math.WGClampMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "max", 
    "min", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGClampMP.max

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGClampMP"
}

### Math.WGClampMP.min

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGClampMP"
}

### Math.WGClampMP.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGClampMP"
}

### Math.WGCombinedMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "rotationSrc", 
    "translationSrc"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGCombinedMP.rotationSrc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGCombinedMP"
}

### Math.WGCombinedMP.translationSrc

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGCombinedMP"
}

**Additional Topics:** Localization and Text

### Math.WGInverseTransform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGInverseTransform.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGInverseTransform"
}

### Math.WGRelatedToTargetMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "source", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGRelatedToTargetMP.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGRelatedToTargetMP"
}

### Math.WGRelatedToTargetMP.target

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGRelatedToTargetMP"
}

### Math.WGReplayAwaredSmoothTranslationOnlyMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Math.WGSmoothTranslationOnlyMP"
  ]
}

**Additional Topics:** Localization and Text, Replays and Battle Recording

### Math.WGSmoothTranslationOnlyMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Localization and Text

### Math.WGSmoothTranslationOnlyMP.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGSmoothTranslationOnlyMP"
}

**Additional Topics:** Localization and Text

### Math.WGStrategicAreaViewMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "", 
    "baseScale", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** User Interface

### Math.WGStrategicAreaViewMP.

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

(self: Math.WGStrategicAreaViewMP, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "Math.WGStrategicAreaViewMP"
}

**Additional Topics:** User Interface

### Math.WGStrategicAreaViewMP.baseScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGStrategicAreaViewMP"
}

**Additional Topics:** User Interface

### Math.WGStrategicAreaViewMP.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGStrategicAreaViewMP"
}

**Additional Topics:** User Interface

### Math.WGTerrainMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "offset", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Maps and Environment

### Math.WGTerrainMP.offset

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGTerrainMP"
}

**Additional Topics:** Maps and Environment

### Math.WGTerrainMP.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGTerrainMP"
}

**Additional Topics:** Maps and Environment

### Math.WGTranslationOnlyMP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Localization and Text

### Math.WGTranslationOnlyMP.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGTranslationOnlyMP"
}

**Additional Topics:** Localization and Text

### Math.WGYawOnlyTransform

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGYawOnlyTransform.source

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGYawOnlyTransform"
}

### Math.calcHullAngle

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

calcHullAngle(arg0: Matrix, arg1: Vector3) -> float

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.clampVector2Length

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clampVector2Length(vector: Vector2, minLength: float, maxLength: Optional[float] = None) -> Vector2

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.clampVector3

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clampVector3(arg0: Vector3, arg1: Vector3, arg2: Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.clampVector3Length

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clampVector3Length(vector: Vector3, minLength: float, maxLength: Optional[float] = None) -> Vector3

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.clampVector4Length

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

clampVector4Length(vector: Vector4, minLength: float, maxLength: Optional[float] = None) -> Vector4

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.createIdentityMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createIdentityMatrix() -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components

### Math.createRTMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createRTMatrix(arg0: Vector3, arg1: Vector3) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.createRotationMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createRotationMatrix(arg0: Vector3) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.createSRTMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createSRTMatrix(arg0: Vector3, arg1: Vector3, arg2: Vector3) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.createTranslationMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createTranslationMatrix(arg0: Vector3) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### Math.createVectorRotationMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

createVectorRotationMatrix(arg0: Vector3, arg1: Vector3) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.getZoneIdFromPosition

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

getZoneIdFromPosition(arg0: Vector2, arg1: Vector2, arg2: Vector3) -> int

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### Math.matrixScale

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

matrixScale(arg0: Vector3, arg1: Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### Math.slerp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

slerp(arg0: Matrix, arg1: Matrix, arg2: float) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- Math.SMAFilter - **INHERITS** -> Math.FIRFilter (Runtime class __bases__)
- Math.SMAFilter - **DECLARES_METHOD** -> Math.SMAFilter.reset (Runtime class dictionary)
- Math.SMAFilter - **DECLARES_PROPERTY** -> Math.SMAFilter.value (Runtime property descriptor)
- Math.SMAFilter - **DECLARES_METHOD** -> Math.SMAFilter.add (Runtime class dictionary)
- Math.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.preMultiply (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.perspectiveProjection (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.set (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.get (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.applyVector (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setElement (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setScale (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.applyToAxis (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.postMultiply (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.lookAt (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.invertOrthonormal (Runtime class dictionary)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.pitch (Runtime property descriptor)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.translation (Runtime property descriptor)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.yaw (Runtime property descriptor)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setRotateY (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setRotateX (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setTranslate (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setRotateZ (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.applyToOrigin (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.orthogonalProjection (Runtime class dictionary)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.scale (Runtime property descriptor)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.applyV4Point (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.getElement (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setRotateYPR (Runtime class dictionary)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.roll (Runtime property descriptor)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.invert (Runtime class dictionary)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.determinant (Runtime property descriptor)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setZero (Runtime class dictionary)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.applyPoint (Runtime class dictionary)
- Math.Matrix - **DECLARES_PROPERTY** -> Math.Matrix.isMirrored (Runtime property descriptor)
- Math.Matrix - **DECLARES_METHOD** -> Math.Matrix.setIdentity (Runtime class dictionary)
- Math.Vector4LFO - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4LFO - **DECLARES_METHOD** -> Math.Vector4LFO.Waveform (Runtime class dictionary)
- Math.Vector4LFO - **DECLARES_PROPERTY** -> Math.Vector4LFO.period (Runtime property descriptor)
- Math.Vector4LFO - **DECLARES_PROPERTY** -> Math.Vector4LFO.waveform (Runtime property descriptor)
- Math.Vector4LFO - **DECLARES_PROPERTY** -> Math.Vector4LFO.amplitude (Runtime property descriptor)
- Math.Vector4LFO - **DECLARES_PROPERTY** -> Math.Vector4LFO.time (Runtime property descriptor)
- Math.Vector4LFO - **DECLARES_PROPERTY** -> Math.Vector4LFO.phase (Runtime property descriptor)
- Math.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.set (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.flatDistTo (Runtime class dictionary)
- Math.Vector2 - **DECLARES_PROPERTY** -> Math.Vector2.y (Runtime property descriptor)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.tuple (Runtime class dictionary)
- Math.Vector2 - **DECLARES_PROPERTY** -> Math.Vector2.length (Runtime property descriptor)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.normalise (Runtime class dictionary)
- Math.Vector2 - **DECLARES_PROPERTY** -> Math.Vector2.lengthSquared (Runtime property descriptor)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.distSqrTo (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.distTo (Runtime class dictionary)
- Math.Vector2 - **DECLARES_PROPERTY** -> Math.Vector2.x (Runtime property descriptor)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.angle (Runtime class dictionary)
- Math.Vector2 - **DECLARES_PROPERTY** -> Math.Vector2.isReference (Runtime property descriptor)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.cross2D (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.getVector (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.scale (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.setVector (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.list (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.setPitchYaw (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.signedAngle (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.flatDistSqrTo (Runtime class dictionary)
- Math.Vector2 - **DECLARES_METHOD** -> Math.Vector2.dot (Runtime class dictionary)
- Math.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.set (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.flatDistTo (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.distTo (Runtime class dictionary)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.pitch (Runtime property descriptor)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.distSqrTo (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.cross2D (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.scale (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.angle (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.setVector (Runtime class dictionary)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.yaw (Runtime property descriptor)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.getVector (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.isZero (Runtime class dictionary)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.lengthSquared (Runtime property descriptor)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.tuple (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.normalise (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.setPitchYaw (Runtime class dictionary)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.isReference (Runtime property descriptor)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.z (Runtime property descriptor)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.list (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.signedAngle (Runtime class dictionary)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.flatDistSqrTo (Runtime class dictionary)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.length (Runtime property descriptor)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.y (Runtime property descriptor)
- Math.Vector3 - **DECLARES_PROPERTY** -> Math.Vector3.x (Runtime property descriptor)
- Math.Vector3 - **DECLARES_METHOD** -> Math.Vector3.dot (Runtime class dictionary)
- Math.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.set (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.flatDistTo (Runtime class dictionary)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.y (Runtime property descriptor)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.tuple (Runtime class dictionary)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.length (Runtime property descriptor)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.normalise (Runtime class dictionary)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.lengthSquared (Runtime property descriptor)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.distSqrTo (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.distTo (Runtime class dictionary)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.x (Runtime property descriptor)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.isReference (Runtime property descriptor)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.cross2D (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.getVector (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.scale (Runtime class dictionary)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.z (Runtime property descriptor)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.setVector (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.list (Runtime class dictionary)
- Math.Vector4 - **DECLARES_PROPERTY** -> Math.Vector4.w (Runtime property descriptor)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.setPitchYaw (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.flatDistSqrTo (Runtime class dictionary)
- Math.Vector4 - **DECLARES_METHOD** -> Math.Vector4.dot (Runtime class dictionary)
- Math.Vector4Product - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Product - **DECLARES_PROPERTY** -> Math.Vector4Product.a (Runtime property descriptor)
- Math.Vector4Product - **DECLARES_PROPERTY** -> Math.Vector4Product.b (Runtime property descriptor)
- Math.Vector4Shader - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Shader - **DECLARES_METHOD** -> Math.Vector4Shader.addOp (Runtime class dictionary)
- Math.Vector4Shader - **DECLARES_METHOD** -> Math.Vector4Shader.getRegister (Runtime class dictionary)
- Math.Vector4Shader - **DECLARES_METHOD** -> Math.Vector4Shader.Op (Runtime class dictionary)
- Math.PyCompoundOscillator - **INHERITS** -> Math.PyOscillator (Runtime class __bases__)
- Math.Vector4Basic - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Basic - **DECLARES_PROPERTY** -> Math.Vector4Basic.value (Runtime property descriptor)
- Math.WGTranslationOnlyMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGTranslationOnlyMP - **DECLARES_PROPERTY** -> Math.WGTranslationOnlyMP.source (Runtime property descriptor)
- Math.Vector4Distance - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Distance - **DECLARES_PROPERTY** -> Math.Vector4Distance.a (Runtime property descriptor)
- Math.Vector4Distance - **DECLARES_PROPERTY** -> Math.Vector4Distance.b (Runtime property descriptor)
- Math.IFilter - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector4Translation - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Translation - **DECLARES_PROPERTY** -> Math.Vector4Translation.source (Runtime property descriptor)
- Math.VectorKeyframe - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.count (Runtime class dictionary)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.extend (Runtime class dictionary)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.clear (Runtime class dictionary)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.remove (Runtime class dictionary)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.pop (Runtime class dictionary)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.append (Runtime class dictionary)
- Math.VectorKeyframe - **DECLARES_METHOD** -> Math.VectorKeyframe.insert (Runtime class dictionary)
- Math.RangeFilter - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.RangeFilter - **DECLARES_METHOD** -> Math.RangeFilter.reset (Runtime class dictionary)
- Math.RangeFilter - **DECLARES_PROPERTY** -> Math.RangeFilter.value (Runtime property descriptor)
- Math.RangeFilter - **DECLARES_PROPERTY** -> Math.RangeFilter.maxLength (Runtime property descriptor)
- Math.RangeFilter - **DECLARES_METHOD** -> Math.RangeFilter.add (Runtime class dictionary)
- Math.MatrixKeyframeVector - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.MatrixKeyframeVector - **DECLARES_METHOD** -> Math.MatrixKeyframeVector.push_back (Runtime class dictionary)
- Math.MatrixKeyframeVector - **DECLARES_METHOD** -> Math.MatrixKeyframeVector.pop_back (Runtime class dictionary)
- Math.MatrixKeyframeVector - **DECLARES_METHOD** -> Math.MatrixKeyframeVector.back (Runtime class dictionary)
- Math.WGClampMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGClampMP - **DECLARES_PROPERTY** -> Math.WGClampMP.source (Runtime property descriptor)
- Math.WGClampMP - **DECLARES_PROPERTY** -> Math.WGClampMP.min (Runtime property descriptor)
- Math.WGClampMP - **DECLARES_PROPERTY** -> Math.WGClampMP.max (Runtime property descriptor)
- Math.FIRFilter - **INHERITS** -> Math.IFilter (Runtime class __bases__)
- Math.FIRFilter - **DECLARES_METHOD** -> Math.FIRFilter.reset (Runtime class dictionary)
- Math.FIRFilter - **DECLARES_PROPERTY** -> Math.FIRFilter.value (Runtime property descriptor)
- Math.FIRFilter - **DECLARES_METHOD** -> Math.FIRFilter.add (Runtime class dictionary)
- Math.Plane - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Plane - **DECLARES_METHOD** -> Math.Plane.intersectRay (Runtime class dictionary)
- Math.Plane - **DECLARES_METHOD** -> Math.Plane.init (Runtime class dictionary)
- Math.WGInverseTransform - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGInverseTransform - **DECLARES_PROPERTY** -> Math.WGInverseTransform.source (Runtime property descriptor)
- Math.MatrixProvider - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.MatrixInverse - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.MatrixInverse - **DECLARES_PROPERTY** -> Math.MatrixInverse.source (Runtime property descriptor)
- Math.WGSmoothTranslationOnlyMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGSmoothTranslationOnlyMP - **DECLARES_PROPERTY** -> Math.WGSmoothTranslationOnlyMP.source (Runtime property descriptor)
- Math.PyOscillator - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.PyOscillator - **DECLARES_METHOD** -> Math.PyOscillator.reset (Runtime class dictionary)
- Math.PyOscillator - **DECLARES_PROPERTY** -> Math.PyOscillator.deviation (Runtime property descriptor)
- Math.PyOscillator - **DECLARES_PROPERTY** -> Math.PyOscillator.constraints (Runtime property descriptor)
- Math.PyOscillator - **DECLARES_PROPERTY** -> Math.PyOscillator.velocity (Runtime property descriptor)
- Math.PyOscillator - **DECLARES_METHOD** -> Math.PyOscillator.applyImpulse (Runtime class dictionary)
- Math.PyOscillator - **DECLARES_PROPERTY** -> Math.PyOscillator.externalForce (Runtime property descriptor)
- Math.PyOscillator - **DECLARES_METHOD** -> Math.PyOscillator.update (Runtime class dictionary)
- Math.Vector4Morph - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Morph - **DECLARES_PROPERTY** -> Math.Vector4Morph.target (Runtime property descriptor)
- Math.Vector4Morph - **DECLARES_PROPERTY** -> Math.Vector4Morph.time (Runtime property descriptor)
- Math.Vector4Morph - **DECLARES_PROPERTY** -> Math.Vector4Morph.duration (Runtime property descriptor)
- Math.PyRandomNoiseOscillatorFlat - **INHERITS** -> Math.PyOscillator (Runtime class __bases__)
- Math.PyNoiseOscillator - **INHERITS** -> Math.PyOscillator (Runtime class __bases__)
- Math.WGReplayAwaredSmoothTranslationOnlyMP - **INHERITS** -> Math.WGSmoothTranslationOnlyMP (Runtime class __bases__)
- Math.Vector4Swizzle - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Swizzle - **DECLARES_PROPERTY** -> Math.Vector4Swizzle.w (Runtime property descriptor)
- Math.Vector4Swizzle - **DECLARES_PROPERTY** -> Math.Vector4Swizzle.y (Runtime property descriptor)
- Math.Vector4Swizzle - **DECLARES_PROPERTY** -> Math.Vector4Swizzle.x (Runtime property descriptor)
- Math.Vector4Swizzle - **DECLARES_PROPERTY** -> Math.Vector4Swizzle.z (Runtime property descriptor)
- Math.OBB - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.OBB - **DECLARES_PROPERTY** -> Math.OBB.matrix (Runtime property descriptor)
- Math.WGBoundMatrixProvider - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGBoundMatrixProvider - **DECLARES_PROPERTY** -> Math.WGBoundMatrixProvider.source (Runtime property descriptor)
- Math.WGBoundMatrixProvider - **DECLARES_PROPERTY** -> Math.WGBoundMatrixProvider.maxBound (Runtime property descriptor)
- Math.WGBoundMatrixProvider - **DECLARES_PROPERTY** -> Math.WGBoundMatrixProvider.minBound (Runtime property descriptor)
- Math.WGAdaptiveMatrixProvider - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGAdaptiveMatrixProvider - **DECLARES_METHOD** -> Math.WGAdaptiveMatrixProvider.setStaticTransform (Runtime class dictionary)
- Math.WGAdaptiveMatrixProvider - **DECLARES_PROPERTY** -> Math.WGAdaptiveMatrixProvider.target (Runtime property descriptor)
- Math.PyRandomNoiseOscillatorSpherical - **INHERITS** -> Math.PyOscillator (Runtime class __bases__)
- Math.Vector4Provider - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector4Provider - **DECLARES_PROPERTY** -> Math.Vector4Provider.value (Runtime property descriptor)
- Math.Vector4Combiner - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Combiner - **DECLARES_PROPERTY** -> Math.Vector4Combiner.a (Runtime property descriptor)
- Math.Vector4Combiner - **DECLARES_PROPERTY** -> Math.Vector4Combiner.b (Runtime property descriptor)
- Math.Vector4Combiner - **DECLARES_METHOD** -> Math.Vector4Combiner.Fn (Runtime class dictionary)
- Math.Vector4Combiner - **DECLARES_PROPERTY** -> Math.Vector4Combiner.fn (Runtime property descriptor)
- Math.Vector4Animation - **INHERITS** -> Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Animation - **DECLARES_PROPERTY** -> Math.Vector4Animation.time (Runtime property descriptor)
- Math.Vector4Animation - **DECLARES_PROPERTY** -> Math.Vector4Animation.duration (Runtime property descriptor)
- Math.Vector4Animation - **DECLARES_PROPERTY** -> Math.Vector4Animation.keyframes (Runtime property descriptor)
- Math.WGCombinedMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGCombinedMP - **DECLARES_PROPERTY** -> Math.WGCombinedMP.translationSrc (Runtime property descriptor)
- Math.WGCombinedMP - **DECLARES_PROPERTY** -> Math.WGCombinedMP.rotationSrc (Runtime property descriptor)
- Math.WGTerrainMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGTerrainMP - **DECLARES_PROPERTY** -> Math.WGTerrainMP.source (Runtime property descriptor)
- Math.WGTerrainMP - **DECLARES_PROPERTY** -> Math.WGTerrainMP.offset (Runtime property descriptor)
- Math.WGRelatedToTargetMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGRelatedToTargetMP - **DECLARES_PROPERTY** -> Math.WGRelatedToTargetMP.source (Runtime property descriptor)
- Math.WGRelatedToTargetMP - **DECLARES_PROPERTY** -> Math.WGRelatedToTargetMP.target (Runtime property descriptor)
- Math.WGStrategicAreaViewMP - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGStrategicAreaViewMP - **DECLARES_PROPERTY** -> Math.WGStrategicAreaViewMP.source (Runtime property descriptor)
- Math.WGStrategicAreaViewMP - **DECLARES_METHOD** -> Math.WGStrategicAreaViewMP. (Runtime class dictionary)
- Math.WGStrategicAreaViewMP - **DECLARES_PROPERTY** -> Math.WGStrategicAreaViewMP.baseScale (Runtime property descriptor)
- Math.Vector4MatrixAdaptor - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.Vector4MatrixAdaptor - **DECLARES_METHOD** -> Math.Vector4MatrixAdaptor.Style (Runtime class dictionary)
- Math.Vector4MatrixAdaptor - **DECLARES_PROPERTY** -> Math.Vector4MatrixAdaptor.source (Runtime property descriptor)
- Math.Vector4MatrixAdaptor - **DECLARES_PROPERTY** -> Math.Vector4MatrixAdaptor.style (Runtime property descriptor)
- Math.Vector4MatrixAdaptor - **DECLARES_PROPERTY** -> Math.Vector4MatrixAdaptor.position (Runtime property descriptor)
- Math.MatrixProduct - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.MatrixProduct - **DECLARES_PROPERTY** -> Math.MatrixProduct.a (Runtime property descriptor)
- Math.MatrixProduct - **DECLARES_PROPERTY** -> Math.MatrixProduct.b (Runtime property descriptor)
- Math.MatrixAnimation - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.MatrixAnimation - **DECLARES_PROPERTY** -> Math.MatrixAnimation.keyframes (Runtime property descriptor)
- Math.MatrixAnimation - **DECLARES_PROPERTY** -> Math.MatrixAnimation.time (Runtime property descriptor)
- Math.MatrixAnimation - **DECLARES_PROPERTY** -> Math.MatrixAnimation.loop (Runtime property descriptor)
- Math.WGYawOnlyTransform - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- Math.WGYawOnlyTransform - **DECLARES_PROPERTY** -> Math.WGYawOnlyTransform.source (Runtime property descriptor)