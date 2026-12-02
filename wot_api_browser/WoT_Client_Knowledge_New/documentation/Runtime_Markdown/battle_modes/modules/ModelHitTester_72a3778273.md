# ModelHitTester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/ModelHitTester
- **Objects:** 110
- **Updated:** 2026-12-02 10:57:00

## Objects

### ModelHitTester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/ModelHitTester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BigWorld", 
    "BoundingBoxManager", 
    "HitTesterManager", 
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "IS_EDITOR", 
    "LOG_DEBUG", 
    "Matrix", 
    "ModelHitTester", 
    "ModelStatus", 
    "ReflectionMetaclass", 
    "SegmentCollisionResult", 
    "SoftException", 
    "Vector2", 
    "_logger", 
    "_xml", 
    "absolute_import", 
    "combineBBoxes", 
    "coneMayHitVolume", 
    "createBBoxManagerForModels", 
    "division", 
    "logging", 
    "math", 
    "namedtuple", 
    "segmentMayHitVehicle", 
    "segmentMayHitVolume", 
    "viewvalues", 
    "with_metaclass"
  ]
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.BoundingBoxManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "activeBBox", 
    "crashedBBox", 
    "normalBBox", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.BoundingBoxManager.activeBBox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.BoundingBoxManager.crashedBBox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.BoundingBoxManager.normalBBox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.BoundingBoxManager.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CLIENT_CAPSULE_TAG", 
    "CLIENT_MODEL_TAG", 
    "CRASHED_MODEL_TAG", 
    "NORMAL_MODEL_TAG", 
    "SERVER_MODEL_TAG", 
    "_HitTesterManager__createHitTester", 
    "activeHitTester", 
    "crashedModelHitTester", 
    "initHitTesters", 
    "loadHitTesters", 
    "modelHitTester", 
    "save", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager._HitTesterManager__createHitTester

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.activeHitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.crashedModelHitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.initHitTesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.loadHitTesters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.modelHitTester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.HitTesterManager.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modelStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.HitTesterManager"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.IS_BOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### ModelHitTester.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ModelHitTester.Matrix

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

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### ModelHitTester.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### ModelHitTester.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface

### ModelHitTester.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables

### ModelHitTester.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### ModelHitTester.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### ModelHitTester.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ModelHitTester__bspModel", 
    "_ModelHitTester__bspModelDown", 
    "_ModelHitTester__bspModelName", 
    "_ModelHitTester__bspModelNameDown", 
    "_ModelHitTester__bspModelNameUp", 
    "_ModelHitTester__bspModelUp", 
    "_ModelHitTester__extraCapsuleScale", 
    "_ModelHitTester__getBspModel", 
    "bbox", 
    "bboxDown", 
    "bboxUp", 
    "bspModelName", 
    "extraCapsuleScale", 
    "getBspModel", 
    "getModel", 
    "isBspModelLoaded", 
    "loadBspModel", 
    "localAnyHitTest", 
    "localCollidesWithTriangle", 
    "localHitTest", 
    "localHitTestFull_debug", 
    "localNearestHitTest", 
    "localSphericHitTest", 
    "releaseBspModel", 
    "worldHitTest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester._ModelHitTester__getBspModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.bspModelName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.extraCapsuleScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.getBspModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.getModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.isBspModelLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.loadBspModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.localAnyHitTest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.localCollidesWithTriangle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.localHitTest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.localHitTestFull_debug

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ModelHitTester.ModelHitTester.localNearestHitTest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.localSphericHitTest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.releaseBspModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelHitTester.worldHitTest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ModelHitTester"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ModelStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CRASHED", 
    "NORMAL"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.ReflectionMetaclass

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### ModelHitTester.ReflectionMetaclass.mro

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

mro() -> list
return a type's method resolution order

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.ReflectionMetaclass"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### ModelHitTester.SegmentCollisionResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SegmentCollisionResult(dist, hitAngleCos, armor)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "armor", 
    "dist", 
    "hitAngleCos"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### ModelHitTester.SegmentCollisionResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.SegmentCollisionResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SegmentCollisionResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.SegmentCollisionResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SegmentCollisionResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.SegmentCollisionResult.armor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### ModelHitTester.SegmentCollisionResult.dist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.SegmentCollisionResult.hitAngleCos

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ModelHitTester.Vector2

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

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### ModelHitTester.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ModelHitTester.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### ModelHitTester.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### ModelHitTester.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.Vector2"
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### ModelHitTester.combineBBoxes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bboxes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.coneMayHitVolume

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.createBBoxManagerForModels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (hitTesterManagers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.segmentMayHitVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, segmentStart, segmentEnd, vehicleCenter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### ModelHitTester.segmentMayHitVolume

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boundingRadius, center, segmentStart, segmentEnd)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### ModelHitTester.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### ModelHitTester.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

## Relationships

- ModelHitTester.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.preMultiply (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.perspectiveProjection (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.set (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.get (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.applyVector (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setElement (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setScale (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.applyToAxis (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.postMultiply (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.lookAt (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.invertOrthonormal (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.pitch (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.translation (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.yaw (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setRotateY (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setRotateX (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setTranslate (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setRotateZ (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.applyToOrigin (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.orthogonalProjection (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.scale (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.applyV4Point (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.getElement (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setRotateYPR (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.roll (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.invert (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.determinant (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setZero (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.applyPoint (Runtime class dictionary)
- ModelHitTester.Matrix - **DECLARES_PROPERTY** -> ModelHitTester.Matrix.isMirrored (Runtime property descriptor)
- ModelHitTester.Matrix - **DECLARES_METHOD** -> ModelHitTester.Matrix.setIdentity (Runtime class dictionary)
- ModelHitTester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- ModelHitTester.HitTesterManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ModelHitTester.HitTesterManager - **DECLARES_METHOD** -> ModelHitTester.HitTesterManager._HitTesterManager__createHitTester (Runtime class dictionary)
- ModelHitTester.HitTesterManager - **DECLARES_METHOD** -> ModelHitTester.HitTesterManager.setStatus (Runtime class dictionary)
- ModelHitTester.HitTesterManager - **DECLARES_METHOD** -> ModelHitTester.HitTesterManager.loadHitTesters (Runtime class dictionary)
- ModelHitTester.HitTesterManager - **DECLARES_METHOD** -> ModelHitTester.HitTesterManager.initHitTesters (Runtime class dictionary)
- ModelHitTester.HitTesterManager - **DECLARES_PROPERTY** -> ModelHitTester.HitTesterManager.activeHitTester (Runtime property descriptor)
- ModelHitTester.HitTesterManager - **DECLARES_PROPERTY** -> ModelHitTester.HitTesterManager.crashedModelHitTester (Runtime property descriptor)
- ModelHitTester.HitTesterManager - **DECLARES_PROPERTY** -> ModelHitTester.HitTesterManager.modelHitTester (Runtime property descriptor)
- ModelHitTester.HitTesterManager - **DECLARES_METHOD** -> ModelHitTester.HitTesterManager.save (Runtime class dictionary)
- ModelHitTester.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- ModelHitTester.SegmentCollisionResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- ModelHitTester.SegmentCollisionResult - **DECLARES_PROPERTY** -> ModelHitTester.SegmentCollisionResult.dist (Runtime property descriptor)
- ModelHitTester.SegmentCollisionResult - **DECLARES_METHOD** -> ModelHitTester.SegmentCollisionResult._replace (Runtime class dictionary)
- ModelHitTester.SegmentCollisionResult - **DECLARES_METHOD** -> ModelHitTester.SegmentCollisionResult._make (Runtime class dictionary)
- ModelHitTester.SegmentCollisionResult - **DECLARES_PROPERTY** -> ModelHitTester.SegmentCollisionResult.armor (Runtime property descriptor)
- ModelHitTester.SegmentCollisionResult - **DECLARES_PROPERTY** -> ModelHitTester.SegmentCollisionResult.hitAngleCos (Runtime property descriptor)
- ModelHitTester.SegmentCollisionResult - **DECLARES_METHOD** -> ModelHitTester.SegmentCollisionResult._asdict (Runtime class dictionary)
- ModelHitTester.ReflectionMetaclass - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ModelHitTester.ReflectionMetaclass - **DECLARES_METHOD** -> ModelHitTester.ReflectionMetaclass.mro (Runtime class dictionary)
- ModelHitTester - **IMPORTS** -> logging (Runtime module namespace reference)
- ModelHitTester.BoundingBoxManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ModelHitTester.BoundingBoxManager - **DECLARES_PROPERTY** -> ModelHitTester.BoundingBoxManager.activeBBox (Runtime property descriptor)
- ModelHitTester.BoundingBoxManager - **DECLARES_PROPERTY** -> ModelHitTester.BoundingBoxManager.normalBBox (Runtime property descriptor)
- ModelHitTester.BoundingBoxManager - **DECLARES_PROPERTY** -> ModelHitTester.BoundingBoxManager.crashedBBox (Runtime property descriptor)
- ModelHitTester.BoundingBoxManager - **DECLARES_METHOD** -> ModelHitTester.BoundingBoxManager.setStatus (Runtime class dictionary)
- ModelHitTester - **IMPORTS** -> items._xml (Runtime module namespace reference)
- ModelHitTester.ModelHitTester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.localSphericHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_PROPERTY** -> ModelHitTester.ModelHitTester.extraCapsuleScale (Runtime property descriptor)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.getBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.loadBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_PROPERTY** -> ModelHitTester.ModelHitTester.bspModelName (Runtime property descriptor)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.localCollidesWithTriangle (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.releaseBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.worldHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.localAnyHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.getModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.localHitTestFull_debug (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.isBspModelLoaded (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.localHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester._ModelHitTester__getBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester - **DECLARES_METHOD** -> ModelHitTester.ModelHitTester.localNearestHitTest (Runtime class dictionary)
- ModelHitTester - **IMPORTS** -> math (Runtime module namespace reference)
- ModelHitTester.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.set (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.flatDistTo (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_PROPERTY** -> ModelHitTester.Vector2.y (Runtime property descriptor)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.tuple (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_PROPERTY** -> ModelHitTester.Vector2.length (Runtime property descriptor)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.normalise (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_PROPERTY** -> ModelHitTester.Vector2.lengthSquared (Runtime property descriptor)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.distSqrTo (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.distTo (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_PROPERTY** -> ModelHitTester.Vector2.x (Runtime property descriptor)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.angle (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_PROPERTY** -> ModelHitTester.Vector2.isReference (Runtime property descriptor)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.cross2D (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.getVector (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.scale (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.setVector (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.list (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.setPitchYaw (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.signedAngle (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.flatDistSqrTo (Runtime class dictionary)
- ModelHitTester.Vector2 - **DECLARES_METHOD** -> ModelHitTester.Vector2.dot (Runtime class dictionary)
- ModelHitTester - **IMPORTS** -> BigWorld (Runtime module namespace reference)